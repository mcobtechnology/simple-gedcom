import pytest
from simple_gedcom import load_gedcom
from simple_gedcom.living import _latest_year, get_living_ids
from simple_gedcom.parser import GedcomParser


def is_living(tmp_path, person, others='', current_year=2026):
    path = tmp_path / 'tree.ged'
    path.write_text(f'0 HEAD\n0 @P@ INDI\n1 NAME A /B/\n{person}\n{others}\n0 TRLR\n')
    parser = GedcomParser()
    parser.parse_file(str(path))
    return '@P@' in get_living_ids(parser, current_year)


@pytest.mark.parametrize('text, year', [
    ('27 Oct 1858', 1858),
    ('ABT 1900', 1900),
    ('BEF 1900', 1900),
    ('before 1900', 1900),
    ('BET 1920 AND 1930', 1930),
    ('FROM 1920 TO 1930', 1930),
    ('1920-1930', 1930),
    ('AFT 1900', None),
    ('after 1900', None),
    ('FROM 1900', None),
    ('', None),
    ('Unknown', None),
])
def test_latest_year(text, year):
    assert _latest_year(text) == year


@pytest.mark.parametrize('person, living', [
    ('1 BIRT\n2 DATE 1925', False),
    ('1 BIRT\n2 DATE 1926', True),
    ('1 BIRT\n2 DATE BEF 1900', False),
    ('1 BIRT\n2 DATE BET 1920 AND 1930', True),
    ('1 BIRT\n2 DATE AFT 1900', True),
    ('1 BIRT\n2 DATE 1990\n1 DEAT', False),
    ('1 BIRT\n2 DATE 1990\n1 DEAT Y', False),
    ('1 BIRT\n2 DATE 1990\n1 DEAT N', True),
    ('1 BIRT\n2 DATE 1990\n1 BURI', False),
    ('1 BIRT\n2 DATE 1990\n1 CREM', False),
    ('1 BIRT\n2 DATE 1990\n1 PROB', False),
    ('1 SEX M', True),
    ('1 RESI\n2 DATE 1925', False),
    ('1 RESI\n2 DATE 1926', True),
    ('1 CHAN\n2 DATE 1900', True),
])
def test_own_record(tmp_path, person, living):
    assert is_living(tmp_path, person) is living


CHILD = '0 @F1@ FAM\n1 HUSB @P@\n1 CHIL @C@\n'
RELATIVES = {
    'parent': '0 @R@ INDI\n1 BIRT\n2 DATE {}\n0 @F@ FAM\n1 HUSB @R@\n1 CHIL @P@',
    'marriage': '0 @F@ FAM\n1 HUSB @P@\n1 MARR\n2 DATE {}',
    'spouse': '0 @R@ INDI\n1 BIRT\n2 DATE {}\n0 @F@ FAM\n1 HUSB @P@\n1 WIFE @R@',
    'child': '0 @C@ INDI\n1 BIRT\n2 DATE {}\n' + CHILD,
    'grandchild': '0 @C@ INDI\n0 @G@ INDI\n1 BIRT\n2 DATE {}\n' + CHILD
                  + '0 @F2@ FAM\n1 WIFE @C@\n1 CHIL @G@',
}


@pytest.mark.parametrize('relative, cutoff', [
    ('parent', 1880), ('marriage', 1935), ('spouse', 1885), ('child', 1940), ('grandchild', 1955),
])
def test_relatives(tmp_path, relative, cutoff):
    others = RELATIVES[relative]
    assert not is_living(tmp_path, '1 SEX M', others.format(cutoff))
    assert is_living(tmp_path, '1 SEX M', others.format(cutoff + 1))
    # The cutoff moves forward with the year
    assert not is_living(tmp_path, '1 SEX M', others.format(cutoff + 1), current_year=2027)


@pytest.mark.parametrize('extended', [False, True])
@pytest.mark.parametrize('marriages', [False, True])
def test_mark_living_is_opt_in(extended, marriages):
    gedcom = load_gedcom('tests/data/tree.ged')
    plain = gedcom.get_person_list(extended=extended, marriages=marriages)
    marked = gedcom.get_person_list(extended=extended, marriages=marriages, mark_living=True)
    assert all('Living' not in row for row in plain)
    assert all(row['Living'] is False for row in marked)
    # Nothing else changes, including column order
    assert [[c for c in row.items() if c[0] != 'Living'] for row in marked] \
        == [list(row.items()) for row in plain]


def test_mark_living_true(tmp_path):
    path = tmp_path / 'tree.ged'
    path.write_text('0 HEAD\n0 @P@ INDI\n1 NAME A /B/\n0 TRLR\n')
    assert load_gedcom(str(path)).get_person_list(mark_living=True)[0]['Living'] is True
