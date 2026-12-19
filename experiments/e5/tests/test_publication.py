import shutil
import pytest
from e5_reference.publication import generate
from verify_publication import verify
@pytest.fixture(scope='module')
def publication(bundle):generate(bundle);return bundle

def test_publication_data_audit(publication):assert verify(publication)['status']=='passed_source_data_contract'

@pytest.mark.parametrize('name',['journal_tables/main_assessments.csv','journal_tables/qualified_evidence.csv','journal_tables/retrospective.csv','figures/01_historical_availability_data.csv','figures/02_assessment_limits_data.csv','figures/03_retrospective_limits_data.csv'])
def test_journal_data_corruption_rejected(publication,name,tmp_path):
 p=tmp_path/'altered';shutil.copytree(publication,p);f=p/name;lines=f.read_text().splitlines();f.write_text('\n'.join(lines[:-1])+'\n')
 with pytest.raises(AssertionError):verify(p)
