import age_v2

def test_check_age():
    # Arrange

    ERROR = -1
    CHILD_PRICE = 7.50
    ADULT_PRICE = 10.50
    SENIOR_PRICE = 6.50



    # Act
    # Invalid
    str_input = age_v2.check_age("XLII")
    flt_input = age_v2.check_age(12.5)
    # Boundary
    low_input = age_v2.check_age(11)
    high_input = age_v2.check_age(115)

    # Expected
    exp_inp_low = age_v2.check_age(12)
    exp_inp = age_v2.check_age(13)
    exp_bnd_high = age_v2.check_age(113)
    exp_inp_high = age_v2.check_age(114)
    exp_adlt = age_v2.check_age(55)

    # Assert
    assert str_input == ERROR
    assert flt_input == ERROR

    assert low_input == ERROR
    assert high_input == ERROR

    assert exp_inp_low == CHILD_PRICE
    assert exp_inp == CHILD_PRICE
    assert exp_bnd_high == SENIOR_PRICE
    assert exp_inp_high == SENIOR_PRICE
    assert exp_adlt == ADULT_PRICE

