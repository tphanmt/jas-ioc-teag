"""Normalized-shape certification, including the reported subnormal failure."""
from fractions import Fraction as F
import math
import pytest
from e2_reference.engine import scale_raw, run_sequence, SCALING_NORMALIZED_TOLERANCE
from e2_reference.fixtures import compatible
from e2_reference.model import DOMAIN,THREAT
from e1_reference.inference import normalize,bounds


def source():return dict(zip(DOMAIN,run_sequence(compatible())[-1]['raw']))


def test_reported_support_preserving_distortion_is_rejected():
    raw=source();factor=3e-323
    unchecked={h:v*factor for h,v in raw.items()}
    assert all(v>0 for v in unchecked.values())
    assert bounds(normalize(unchecked)[1],THREAT)[2]==pytest.approx(1/6,abs=1e-12,rel=0)
    with pytest.raises(ValueError,match='distorts normalized grades'):
        scale_raw(raw,factor)

@pytest.mark.parametrize('mantissa',range(1,129))
def test_subnormal_sweep_accepts_only_shape_preserving_products(mantissa):
    raw=source();factor=mantissa*math.ulp(0.)
    products={h:v*factor for h,v in raw.items()}
    if any(products[h]==0 and raw[h]>0 for h in raw):
        with pytest.raises(ValueError,match='underflows'):scale_raw(raw,factor)
        return
    tolerance=F(str(SCALING_NORMALIZED_TOLERANCE))
    exact_errors=[abs(F.from_float(products[h])/F.from_float(max(products.values()))-
                     F.from_float(raw[h])/F.from_float(max(raw.values()))) for h in raw]
    if max(exact_errors)>tolerance:
        with pytest.raises(ValueError,match='distorts normalized grades'):scale_raw(raw,factor)
    else:
        scaled=scale_raw(raw,factor)
        assert all(v>0 for v in scaled.values())
        assert bounds(normalize(scaled)[1],THREAT)[2]==pytest.approx(.2,abs=1e-12,rel=0)


def test_uniform_subnormal_field_is_allowed_when_no_shape_is_lost():
    raw=dict.fromkeys(DOMAIN,1.)
    assert set(normalize(scale_raw(raw,3e-323))[1].values())=={1.}


def test_normal_values_and_total_contradiction():
    raw=source()
    for factor in (.01,.1,.5,1.,1e-300):
        assert bounds(normalize(scale_raw(raw,factor))[1],THREAT)[2]==pytest.approx(.2,abs=1e-12,rel=0)
    assert set(scale_raw(dict.fromkeys(DOMAIN,0.),.2).values())=={0.}
