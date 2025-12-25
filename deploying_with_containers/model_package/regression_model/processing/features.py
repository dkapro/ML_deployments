from typing import List

import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class TemporalVariableTransformer(BaseEstimator, TransformerMixin):

    def __init__(self, variables: List[str], reference_variable: str):
        if not isinstance(variables, list):
            raise ValueError("Variables should be a List")

        self.variables= variables
        self.reference_variable = reference_variable

    def  fit(self,x: pd.DataFrame,y: pd.Series=None):
        return self

    def transform(self, x:pd.DataFrame) -> pd.DataFrame:
        x =  x.copy()
        for feature in self.variables:
            x[feature]=x[self.reference_variable]-x[feature]
        return x


class Mapper(BaseEstimator, TransformerMixin):
    def __init__(self, variables: List[str], mappings: dict):
        if not isinstance(variables, list):
            raise ValueError("Variables should be alist")

        self.variables = variables
        self.mappings = mappings

    def  fit(self,x: pd.DataFrame,y: pd.Series=None):
        return self

    def transform(self, x:pd.DataFrame) -> pd.DataFrame:
        x =  x.copy()
        for feature in self.variables:
            x[feature]=x[feature].map(self.mappings)
        return x