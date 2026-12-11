"""Relative importance ("weights") of groups of variables in a linear regression.

The weight of a group is its *general dominance* (Budescu, 1993; Azen and
Budescu, 2003): the increase in R^2 when the group is added to a model,
averaged first over all subsets of the other groups of the same size, then
over the subset sizes. The weights of all groups add up exactly to the R^2 of
the full model, so they can be read as shares of the explained variance.

Groups are given as lists of patsy formula terms, so the coding is identical
to the statsmodels formulas used elsewhere in the project, e.g.

    groups = {
        "Occupation": ["C(OCCUPATION, Treatment(reference=2))"],
        "Age": ["STAT_AGE_CENTERED", "STAT_AGE_SQUARED"],
        ...
    }

A categorical variable (all its dummies) or several related terms enter and
leave the model together. All 2^p - 1 subset models are fitted from the
cross-product matrix of the centred design, computed once, so 19 groups
(524,287 regressions) take about a minute.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import patsy


def group_design(df: pd.DataFrame, groups: dict[str, list[str]]) -> tuple[np.ndarray, list[np.ndarray]]:
    """Design matrix of all groups (without intercept) and the column indices of each group."""
    formula = "1 + " + " + ".join(term for terms in groups.values() for term in terms)
    design = patsy.dmatrix(formula, df, return_type="dataframe", NA_action="raise")
    design = design.drop(columns="Intercept")

    columns = list(design.columns)
    index = {name: i for i, name in enumerate(columns)}
    group_columns = []
    for terms in groups.values():
        own = patsy.dmatrix("1 + " + " + ".join(terms), df, return_type="dataframe")
        names = [c for c in own.columns if c != "Intercept"]
        missing = [n for n in names if n not in index]
        if missing:
            raise KeyError(f"Columns not found in the full design: {missing}")
        group_columns.append(np.array([index[n] for n in names]))
    return design.to_numpy(dtype=float), group_columns


def subset_r2(X: np.ndarray, y: np.ndarray, group_columns: list[np.ndarray]) -> np.ndarray:
    """R^2 of the OLS model for every subset of groups (index = bit mask of the groups)."""
    Xc = X - X.mean(axis=0)
    yc = y - y.mean()
    xtx, xty, yty = Xc.T @ Xc, Xc.T @ yc, yc @ yc

    p = len(group_columns)
    r2 = np.zeros(2 ** p)
    for mask in range(1, 2 ** p):
        cols = np.concatenate([group_columns[i] for i in range(p) if mask >> i & 1])
        a, b = xtx[np.ix_(cols, cols)], xty[cols]
        try:
            beta = np.linalg.solve(a, b)
        except np.linalg.LinAlgError:
            beta = np.linalg.lstsq(a, b, rcond=None)[0]
        r2[mask] = b @ beta / yty
    return r2


def general_dominance(r2: np.ndarray, names: list[str]) -> pd.Series:
    """General dominance weight of each group from the R^2 of all subsets."""
    p = len(names)
    masks = np.arange(2 ** p)
    sizes = np.array([bin(m).count("1") for m in masks])
    weights = {}
    for i, name in enumerate(names):
        bit = 1 << i
        without = masks[(masks & bit) == 0]
        gains = r2[without | bit] - r2[without]
        k = sizes[without]
        weights[name] = np.mean([gains[k == size].mean() for size in range(p)])
    return pd.Series(weights, name="weight")


def dominance_weights(df: pd.DataFrame, outcome: str,
                      groups: dict[str, list[str]]) -> tuple[pd.Series, float]:
    """General dominance weights of each group and the R^2 of the full model.

    ``df`` must already be the complete-case sample, so that every subset
    model is fitted on exactly the same observations.
    """
    X, group_columns = group_design(df, groups)
    y = df[outcome].to_numpy(dtype=float)
    r2 = subset_r2(X, y, group_columns)
    weights = general_dominance(r2, list(groups))
    full_r2 = float(r2[-1])
    assert abs(weights.sum() - full_r2) < 1e-8, (weights.sum(), full_r2)
    return weights, full_r2
