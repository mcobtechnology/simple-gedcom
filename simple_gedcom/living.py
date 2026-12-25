import re
from datetime import date
from typing import List, Optional, Set
from .elements import GedcomElement, Person
from .marriages import _build_spouse_families_index
from .parser import GedcomParser

# Someone born more than this many years ago is presumed deceased
MAX_AGE = 100

_DEATH_TAGS = ('DEAT', 'BURI', 'CREM', 'PROB')

# Life events only: record-keeping dates such as CHAN (last edited) are not evidence
_EVENT_TAGS = _DEATH_TAGS + (
    'BIRT', 'CHR', 'BAPM', 'ADOP', 'BARM', 'BASM', 'BLES', 'CHRA', 'CONF', 'FCOM',
    'ORDN', 'NATU', 'EMIG', 'IMMI', 'CENS', 'RESI', 'WILL', 'GRAD', 'RETI', 'EDUC',
    'OCCU', 'PROP', 'EVEN', 'FACT', '_MILT',
)

_YEAR_RE = re.compile(r'\b\d{3,4}\b')
_OPEN_START_RE = re.compile(r'^\s*(?:AFT|AFTER|FROM|SINCE)\b', re.IGNORECASE)
_END_RE = re.compile(r'\b(?:TO|AND|BEF|BEFORE|UNTIL)\b|-', re.IGNORECASE)


def _latest_year(date_str: str) -> Optional[int]:
    """Latest year a date allows, or None if it has no year or is open-ended ("AFT 1900")."""
    text = re.sub(r'\(.*?\)', '', date_str)
    if _OPEN_START_RE.match(text) and not _END_RE.search(text):
        return None
    years = [int(year) for year in _YEAR_RE.findall(text)]
    return max(years) if years else None


def _event_years(element: GedcomElement, tags) -> List[int]:
    years = []
    for tag in tags:
        for event in element.get_child_elements(tag):
            for date_element in event.get_child_elements('DATE'):
                year = _latest_year(date_element.get_value())
                if year is not None:
                    years.append(year)
    return years


def _has_death_event(person: Person) -> bool:
    return any(
        event.get_value().strip().upper() != 'N'
        for tag in _DEATH_TAGS
        for event in person.get_child_elements(tag)
    )


def get_living_ids(parser: GedcomParser, current_year: int = None) -> Set[str]:
    """IDs of people who are living, or who cannot be shown to be deceased.

    Args:
        current_year: year the cutoffs are measured from; defaults to this year
    """
    if current_year is None:
        current_year = date.today().year
    cutoff = current_year - MAX_AGE - 1

    individuals = parser.get_individuals()
    families = _build_spouse_families_index(parser)
    earliest_event = {
        person_id: min(_event_years(person, _EVENT_TAGS), default=None)
        for person_id, person in individuals.items()
    }

    def has_event_by(person_ids, year: int) -> bool:
        return any(
            earliest_event.get(person_id) is not None and earliest_event[person_id] <= year
            for person_id in person_ids
        )

    def children_of(person_id: str) -> Set[str]:
        return {child for family in families.get(person_id, []) for child in family.get_children()}

    def is_deceased(person_id: str, person: Person) -> bool:
        if _has_death_event(person):
            return True

        birth_years = _event_years(person, ('BIRT',))
        if birth_years:
            return max(birth_years) <= cutoff

        # No usable birth year: look for other evidence
        if has_event_by([person_id], cutoff):
            return True
        if has_event_by([p.get_pointer() for p in parser.get_parents(person)], cutoff - 45):
            return True

        own_families = families.get(person_id, [])
        if any(year <= cutoff + 10 for f in own_families for year in _event_years(f, ('MARR',))):
            return True

        spouses = {s for f in own_families for s in (f.get_husband(), f.get_wife())} - {person_id}
        if has_event_by(spouses, cutoff - 40):
            return True

        children = children_of(person_id)
        if has_event_by(children, cutoff + 15):
            return True
        grandchildren = {g for child in children for g in children_of(child)}
        return has_event_by(grandchildren, cutoff + 30)

    return {pid for pid, person in individuals.items() if not is_deceased(pid, person)}
