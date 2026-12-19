import pytest,json
from e5_reference.run import execute
from verify_exports import load,expected_configurations
@pytest.fixture(scope='session')
def bundle(tmp_path_factory):
 p=tmp_path_factory.mktemp('E5');execute(p);return p
@pytest.fixture(scope='session')
def data():return load()
@pytest.fixture(scope='session')
def rows(bundle):return {r['configuration_id']:r for r in json.loads((bundle/'configurations.json').read_text())}
