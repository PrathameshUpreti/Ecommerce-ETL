import re
from numbers import Integral

import numpy as np
import pandas as pd

##---- cleaning product title------

def clean_title(value):

    if not value:
        return None

    value = value.strip().split(" - ")

    return value[0].strip()


### process prd price------

def process_value(value):

    if not value:
        return np.nan


    if value > 0:
        return value

    return np.nan


### category 

def clean_category(value):

    if pd.isna(value) or not str(value).strip():
        return "Unknown"

    value = value.strip().title()

    return value


def clean_value(value):

    if not isinstance(value, Integral):
        return None

    if value <0:
        return None

    return int(value)


###================================

def clean_email(value):

    pattern = r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$"

    if not isinstance(value,str) or pd.isna(value):
        return None

    value = value.strip().lower()

    if not re.match(pattern,value):
        return None

    return value

    



