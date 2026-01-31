from Backend import db_helper
import pytest


def test_fetch_expense_for_date():
    expense=db_helper.fetch_expense_for_date('2024-08-15')
    assert len(expense)==1
    assert expense[0]['amount']==10
    #Actually Testing is Done on test database 