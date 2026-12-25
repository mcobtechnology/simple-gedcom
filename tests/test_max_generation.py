import pytest
from simple_gedcom import load_gedcom, get_pedigree


def load(tmp_path, body):
    path = tmp_path / 'tree.ged'
    path.write_text(f'0 HEAD\n{body}0 TRLR\n')
    return load_gedcom(str(path))


def chain(length):
    """A line of fathers: @I1@ is the youngest, @I<length>@ the oldest"""
    people = ''.join(f'0 @I{i}@ INDI\n1 NAME P{i} /X/\n' for i in range(1, length + 1))
    families = ''.join(f'0 @F{i}@ FAM\n1 HUSB @I{i + 1}@\n1 CHIL @I{i}@\n' for i in range(1, length))
    return people + families


def test_matches_pedigree():
    gedcom = load_gedcom('tests/data/tree.ged')
    pedigree = get_pedigree(gedcom._parser, max_generations=50)
    assert gedcom.get_max_generation() == max(row['Generation'] for row in pedigree)


def test_goes_past_pedigree_default(tmp_path):
    gedcom = load(tmp_path, chain(15))
    assert gedcom.get_max_generation() == 15
    assert gedcom.get_max_generation('@I10@') == 6
    assert gedcom.get_max_generation('@I15@') == 1


def test_pedigree_max_generations(tmp_path):
    gedcom = load(tmp_path, chain(15))
    assert len(gedcom.get_pedigree()) == 11  # home person + 10 generations
    assert len(gedcom.get_pedigree(max_generations=3)) == 4
    assert len(gedcom.get_pedigree(max_generations=14)) == 15


def test_uses_longest_line(tmp_path):
    mother = '0 @M@ INDI\n1 NAME M /Y/\n'
    body = chain(4).replace('1 HUSB @I2@\n', '1 HUSB @I2@\n1 WIFE @M@\n')
    assert load(tmp_path, body + mother).get_max_generation() == 4


def test_loop_terminates(tmp_path):
    loop = '0 @F9@ FAM\n1 HUSB @I1@\n1 CHIL @I3@\n'
    assert load(tmp_path, chain(3) + loop).get_max_generation() == 3


def test_no_people(tmp_path):
    assert load(tmp_path, '').get_max_generation() == 0


def test_unknown_person(tmp_path):
    with pytest.raises(ValueError):
        load(tmp_path, chain(1)).get_max_generation('@NOPE@')
