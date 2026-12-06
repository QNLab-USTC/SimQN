import numpy as np

from qns.models.qubit.const import QUBIT_STATE_0, QUBIT_STATE_1, QUBIT_STATE_P
from qns.models.qubit.decoherence import BitFlipError, DephaseError, DissipationError
from qns.models.qubit.factory import QubitFactory


def test_measure_applies_measure_error_model():
    """
    Qubit.measure() must forward measure_decoherence_rate to the measure
    error model as the error probability.
    """
    q = QubitFactory(measure_error_model=BitFlipError,
                     measure_decoherence_rate=1.0)(QUBIT_STATE_0)
    assert q.measure() == 1

    q = QubitFactory(measure_error_model=BitFlipError,
                     measure_decoherence_rate=0.0)(QUBIT_STATE_0)
    assert q.measure() == 0


def test_measure_x_applies_measure_error_model():
    """
    measureX() already passed the rate positionally; its behavior must be
    unchanged.
    """
    q = QubitFactory(measure_error_model=DephaseError,
                     measure_decoherence_rate=1.0)(QUBIT_STATE_P)
    assert q.measureX() == 1

    q = QubitFactory(measure_error_model=DephaseError,
                     measure_decoherence_rate=0.0)(QUBIT_STATE_P)
    assert q.measureX() == 0


def test_measure_z_applies_error_model_once():
    """
    measureZ() must apply the measure error model exactly once: a second
    bit flip with p=1 would return the qubit to |0> and produce 0.
    """
    q = QubitFactory(measure_error_model=BitFlipError,
                     measure_decoherence_rate=1.0)(QUBIT_STATE_0)
    assert q.measureZ() == 1


def test_measure_with_dissipation_error_model():
    """
    A firing DissipationError must collapse the qubit to |0> without
    re-entering the measure error model (which would recurse without
    bound once measure() forwards the rate).
    """
    q = QubitFactory(measure_error_model=DissipationError,
                     measure_decoherence_rate=1.0)(QUBIT_STATE_1)
    assert q.measure() == 0
    assert np.allclose(q.state.rho, np.array([[1, 0], [0, 0]]))
