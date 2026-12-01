import pytest
import pandas as pd

from src.churn_utils import (
    calculate_churn_rate,
    validate_customer_data
)

@pytest.fixture
def valid_customer_data():

    return pd.DataFrame({
        "customer_id": [1001, 1002],
        "monthly_charges": [1200, 800],
        "tenure_months": [24, 12],
        "subscription": ["Premium", "Standard"],
        "contract_type": ["Yearly", "Monthly"],
        "payment_method": ["UPI", "Credit Card"],
        "city": ["Surat", "Mumbai"],
        "gender": ["Male", "Female"],
        "churn": ["No", "Yes"]
    })

def test_valid_customer_data(valid_customer_data):
    assert validate_customer_data(valid_customer_data) is True

def test_missing_required_column(valid_customer_data):

    df = valid_customer_data.drop(columns=["city"])

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_customer_data(df)

def test_empty_dataset(valid_customer_data):

    df = valid_customer_data.iloc[0:0]

    with pytest.raises(ValueError, match="Dataset contains no customers"):
        validate_customer_data(df)

def test_missing_customer_id(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "customer_id"] = None

    with pytest.raises(ValueError, match="Customer ID contains missing values"):
        validate_customer_data(df)

def test_duplicate_customer_id(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[1, "customer_id"] = 1001

    with pytest.raises(ValueError, match="Duplicate customer IDs found"):
        validate_customer_data(df)


def test_missing_churn_value(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "churn"] = None

    with pytest.raises(ValueError, match="Churn column contains missing values"):
        validate_customer_data(df)

def test_invalid_churn_value(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "churn"] = "Maybe"

    with pytest.raises(ValueError, match="Invalid churn values found"):
        validate_customer_data(df)

def test_missing_monthly_charges(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "monthly_charges"] = None

    with pytest.raises(
        ValueError,
        match="Monthly charges contain missing values"
    ):
        validate_customer_data(df)

def test_negative_monthly_charges(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "monthly_charges"] = -500

    with pytest.raises(
        ValueError,
        match="Monthly charges cannot be negative"
    ):
        validate_customer_data(df)

def test_missing_tenure(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "tenure_months"] = None

    with pytest.raises(
        ValueError,
        match="Tenure contains missing values"
    ):
        validate_customer_data(df)

@pytest.mark.parametrize("tenure", [0, -5])
def test_invalid_tenure(valid_customer_data, tenure):

    df = valid_customer_data.copy()

    df.loc[0, "tenure_months"] = tenure

    with pytest.raises(
        ValueError,
        match="Tenure must be greater than zero"
    ):
        validate_customer_data(df)

def test_zero_monthly_charges(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "monthly_charges"] = 0

    assert validate_customer_data(df) is True 

def test_one_month_tenure(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "tenure_months"] = 1

    assert validate_customer_data(df) is True

def test_invalid_subscription(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "subscription"] = "Gold"

    with pytest.raises(
        ValueError,
        match="Invalid subscription values found"
    ):
        validate_customer_data(df)    

@pytest.mark.parametrize(
    "subscription",
    ["Basic", "Standard", "Premium", "Unknown"]
)
def test_valid_subscription(valid_customer_data, subscription):

    df = valid_customer_data.copy()

    df.loc[0, "subscription"] = subscription

    assert validate_customer_data(df) is True

def test_invalid_contract_type(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "contract_type"] = "Quarterly"

    with pytest.raises(
        ValueError,
        match="Invalid contract type found"
    ):
        validate_customer_data(df)

@pytest.mark.parametrize(
    "contract",
    ["Monthly", "Yearly"]
)
def test_valid_contract_type(valid_customer_data, contract):

    df = valid_customer_data.copy()

    df.loc[0, "contract_type"] = contract

    assert validate_customer_data(df) is True

def test_invalid_payment_method(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "payment_method"] = "Cash"

    with pytest.raises(
        ValueError,
        match="Invalid payment method found"
    ):
        validate_customer_data(df)

@pytest.mark.parametrize(
    "payment_method",
    ["UPI", "Credit Card", "Debit Card", "Net Banking"]
)
def test_valid_payment_method(valid_customer_data, payment_method):

    df = valid_customer_data.copy()

    df.loc[0, "payment_method"] = payment_method

    assert validate_customer_data(df) is True

def test_invalid_gender(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "gender"] = "Other"

    with pytest.raises(
        ValueError,
        match="Invalid gender value found"
    ):
        validate_customer_data(df)   

@pytest.mark.parametrize(
    "gender",
    ["Male", "Female"]
)
def test_valid_gender(valid_customer_data, gender):

    df = valid_customer_data.copy()

    df.loc[0, "gender"] = gender

    assert validate_customer_data(df) is True

def test_invalid_city(valid_customer_data):

    df = valid_customer_data.copy()

    df.loc[0, "city"] = "Ahmedabad"

    with pytest.raises(
        ValueError,
        match="Invalid city value found"
    ):
        validate_customer_data(df)

def test_zero_total_with_churned_customers():

    with pytest.raises(ValueError):
        calculate_churn_rate(5, 0)        

def test_calculate_churn_rate():
    assert calculate_churn_rate(10, 50) == 20.0


def test_zero_customers():
    assert calculate_churn_rate(0, 0) == 0


def test_negative_customers():
    with pytest.raises(ValueError):
        calculate_churn_rate(-5, 50)


def test_churned_greater_than_total():
    with pytest.raises(ValueError):
        calculate_churn_rate(60, 50)

def test_no_churned_customers():
    assert calculate_churn_rate(0, 50) == 0     

@pytest.mark.parametrize(
    "churned, total, expected",
    [
        (10, 50, 20.0),
        (5, 50, 10.0),
        (25, 50, 50.0),
        (0, 50, 0.0),
    ]
)
def test_churn_rate_multiple_values(churned, total, expected):
    assert calculate_churn_rate(churned, total) == expected       