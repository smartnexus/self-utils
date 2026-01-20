import datetime
import numpy as np
from matrix import get_indexes

def get_interaction_constraints(size):
    arr = [
        get_indexes('irrigation_lags', size) + get_indexes('irrigation_outline', size),
        get_indexes('weather_lags', size) + get_indexes('weather_predictions', size),
        get_indexes('irrigation_outline', size) + get_indexes('weather_predictions', size),
        get_indexes('humidity_lags', size) + get_indexes('irrigation_lags', size) + get_indexes('weather_lags', size),  
    ]

    return str(arr)

def get_feature_weights(trial, size):
    return [trial.suggest_float('h_lags_weight', 0.75, 1) for _ in range(size)] + \
        [trial.suggest_float('i_lags_weight', 0.5, 1) for _ in range(size)] + \
        [trial.suggest_float('i_outl_weight', 0.75, 1) for _ in range(size)] + \
        [trial.suggest_float('w_lags_weight', 0.5, 1) for _ in range(6)] + \
        [trial.suggest_float('w_pred_weight', 0.75, 1) for _ in range(6)] + \
        [1.0] # soil_cluster 


def generate_monotonic_constraints(h_lags, i_lags, i_profs, size):
    """
    This function creates a list of monotonic constraints for XGBoost models 
    based on the input lagged features for humidity, irrigation, and irrigation profiles. 
    The constraints are represented as integers (1 for increasing, 0 for no constraint).

    Parameters
    ----------
    h_lags : int
        Indicator for humidity lagged features (1 for increasing, 0 for no constraint).
    i_lags : int
        Indicator for irrigation lagged features (1 for increasing, 0 for no constraint).
    i_profs : int
        Indicator for irrigation profile features (1 for increasing, 0 for no constraint).

    Returns
    -------
    list
        A list of integers representing the monotonic constraints for the features.

    """
    constraints = []

    if h_lags == 1:
        constraints.extend(np.ones(size, dtype=int).tolist())
    elif h_lags == -1:
        constraints.extend(np.negative(np.ones(size, dtype=int)).tolist())
    elif h_lags == 0:
        constraints.extend(np.zeros(size, dtype=int).tolist())

    if i_lags == 1:
        constraints.extend(np.ones(size, dtype=int).tolist())
    elif i_lags == -1:
        constraints.extend(np.negative(np.ones(size, dtype=int)).tolist())
    elif i_lags == 0:
        constraints.extend(np.zeros(size, dtype=int).tolist())

    if i_profs == 1:
        constraints.extend(np.ones(size, dtype=int).tolist())
    elif i_profs == -1:
        constraints.extend(np.negative(np.ones(size, dtype=int)).tolist())
    elif i_profs == 0:
        constraints.extend(np.zeros(size, dtype=int).tolist())

    return tuple(constraints)

def split_train_test(df, KFold, cross_validation_index):
    """
    Splits the DataFrame into training and testing sets based on KFold cross-validation.

    Parameters
    ----------
    df : pandas.DataFrame
        The DataFrame to split.
    KFold : sklearn.model_selection.KFold
        The KFold object for cross-validation.
    cross_validation_index : int
        The index of the current fold.

    Returns
    -------
    tuple
        A tuple containing the training and testing DataFrames.
    """
    train_index, test_index = list(KFold.split(df))[cross_validation_index]
    train_df = df.iloc[train_index]
    test_df = df.iloc[test_index]
    
    return train_df, test_df

def quantile_error(alpha, true, pred):
    acc_err = np.apply_along_axis(lambda x: quantile_calc(alpha, x[0], x[1]), 1, np.column_stack((true, pred)))
    return np.mean(acc_err, axis=0)

def quantile_calc(alpha, true, pred):
    return np.maximum(alpha * (true - pred), (1 - alpha) * (pred - true))