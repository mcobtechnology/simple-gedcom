from typing import List
from .parser import GedcomParser
from .people import get_person_list, find_persons_by_name, save_person_list_to_csv
from .pedigree import get_pedigree, get_max_generation, save_pedigree_to_csv
from .pedigree import show_generation_counts, show_pedigree_duplicates
from .sources import get_source_list, get_person_source_list, get_pedigree_source_list
from .sources import save_source_list_to_csv, save_person_source_list_to_csv, save_pedigree_source_list_to_csv
from .marriages import get_marriages
from .census import get_residence_list, get_census_list

class GedcomFile:
    """Wrapper class for GEDCOM file operations"""
    
    def __init__(self, file_path: str):
        self._parser = GedcomParser()
        self._parser.parse_file(file_path)
    
    def get_person_list(self, extended: bool = False, marriages: bool = False, mark_living: bool = False) -> List[dict]:
        return get_person_list(self._parser, extended=extended, marriages=marriages, mark_living=mark_living)

    def get_marriages(self) -> List[dict]:
        return get_marriages(self._parser)

    def save_person_list_to_csv(self, output_filename: str = None, extended: bool = False, marriages: bool = False) -> str:
        return save_person_list_to_csv(self._parser, output_filename, extended=extended, marriages=marriages)

    def get_residence_list(self) -> List[dict]:
        return get_residence_list(self._parser)

    def get_census_list(self) -> List[dict]:
        return get_census_list(self._parser)
    
    def find_persons_by_name(self, first_name: str = None, last_name: str = None) -> list:
        return find_persons_by_name(self._parser, first_name, last_name)

    def get_source_list(self) -> List[dict]:
        return get_source_list(self._parser)
    
    def save_source_list_to_csv(self, output_filename: str = None):
        return save_source_list_to_csv(self._parser, output_filename)

    def save_person_source_list_to_csv(self, output_filename: str = None):
        return save_person_source_list_to_csv(self._parser, output_filename)

    def get_person_source_list(self) -> List[dict]:
        return get_person_source_list(self._parser)
    
    def get_pedigree(self, person_pointer: str = None, max_generations: int = 10) -> List[dict]:
        return get_pedigree(self._parser, person_pointer, max_generations)

    def get_max_generation(self, person_pointer: str = None) -> int:
        return get_max_generation(self._parser, person_pointer)

    def show_generation_counts(self, pedigree):
        return show_generation_counts(pedigree)

    def show_pedigree_duplicates(self, pedigree):
        return show_pedigree_duplicates(pedigree)

    def save_pedigree_to_csv(self, output_filename: str = None):
        return save_pedigree_to_csv(self._parser, output_filename)
    
    def get_pedigree_source_list(self) -> List[dict]:
        return get_pedigree_source_list(self._parser)

    def save_pedigree_source_list_to_csv(self, output_filename: str = None):
        return save_pedigree_source_list_to_csv(self._parser, output_filename)

def load_gedcom(file_path: str) -> GedcomFile:
    """Load a GEDCOM file for analysis"""
    return GedcomFile(file_path)

