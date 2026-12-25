# Simple GEDCOM Parser

A simplified Python library for extracting genealogy data from GEDCOM files:

1. **Extract basic person data** - Get a list of people with vital information
2. **Extract sources** - Get lists of documentary sources
3. **Extract pedigree** - Get direct ancestors

## Features

- Parse GEDCOM 5.5 files
- Extract person data: names, birth/death dates and places, parents
- Flexible person data options: basic, extended (suffix, gender, status), or with marriages
- Optionally mark each person as living or deceased, so you can decide what to hide
- Extract marriage data: spouses, marriage dates, and family IDs
- Extract source citations linked to individuals
- Extract pedigree
- Simple, clean API designed for data analysis and writing to csv files

## Quick Start

```python

# Read a GEDCOM file and write lists to CSV files
from simple_gedcom import load_gedcom

gedcom = load_gedcom('data/tree.ged')

gedcom.save_person_list_to_csv()
gedcom.save_person_list_to_csv(extended=True)
gedcom.save_person_list_to_csv(marriages=True)
gedcom.save_person_list_to_csv(extended=True, marriages=True)

gedcom.save_pedigree_to_csv()

gedcom.save_source_list_to_csv()

gedcom.save_person_source_list_to_csv()

# pedigree analytics
pedigree = gedcom.get_pedigree()

gedcom.show_generation_counts(pedigree) 

gedcom.show_pedigree_duplicates(pedigree) 

# Furthest back generation in the file (the home person is generation 1)
# Not limited to the generations returned by get_pedigree()
gedcom.get_max_generation()
gedcom.get_max_generation("@I162694122750@")

# Use pandas to display lists
import pandas as pd

# Basic person list
person_list = gedcom.get_person_list()

# With extended fields (suffix, gender, status)
person_list = gedcom.get_person_list(extended=True)

# With marriage columns (spouse names, marriage dates, family IDs)
person_list = gedcom.get_person_list(marriages=True)

# Combined
person_list = gedcom.get_person_list(extended=True, marriages=True)

# With a Living column (True or False)
# See "Living People" below for the rules
person_list = gedcom.get_person_list(mark_living=True)

df_person_list = pd.DataFrame(person_list)
print(df_person_list.head())

sources = gedcom.get_source_list()
df_sources = pd.DataFrame(sources)
print(df_sources.head()) 

person_sources = gedcom.get_person_source_list()
df_person_sources = pd.DataFrame(person_sources)
print(df_person_sources.head())

pedigree = gedcom.get_pedigree()
df_pedigree = pd.DataFrame(pedigree)
print(df_pedigree.head())

# Search by name
found = gedcom.find_persons_by_name(first_name="Theodore")
df_found = pd.DataFrame(found)
print(df_found.head())

# Show the pedigree for a specific person (by ID)
pedigree = gedcom.get_pedigree("@I162694122750@")
df_pedigree = pd.DataFrame(pedigree)
print(df_pedigree.head())

# Go back further than the default 10 generations of ancestors
pedigree = gedcom.get_pedigree(max_generations=20)

```

## Living People

`get_person_list(mark_living=True)` adds a `Living` column (`True` or `False`). It only marks people: nothing is removed or hidden. If you remove living people from the list, their names can still appear as a parent or spouse in a deceased person's row.

The years shown are for 2026 and move forward by one each year.

1. A person is **deceased** if they have a death, burial, cremation or probate event, even without a date or place. An event marked "N" (did not happen) does not count.
2. Otherwise, a person with a birth year is **deceased** if it is 1925 or earlier, and **living** if it is 1926 or later.
3. A person with no usable birth year is **deceased** if at least one of these is true:
   - They have any dated event in 1925 or earlier.
   - A parent has any dated event in 1880 or earlier.
   - They married in 1935 or earlier.
   - A spouse has any dated event in 1885 or earlier.
   - A child has any dated event in 1940 or earlier.
   - A grandchild has any dated event in 1955 or earlier.
4. Anyone not decided by these rules is marked as **living**.

**Dates:** if a date is a range, the later year is used. "Before 1900" is treated as 1900. An open-ended date such as "after 1900" is treated as having no year. Record-keeping dates, such as when an entry was last changed, are ignored.

**Source:** rule 3 is based on the rules in [webtrees](https://github.com/fisharebest/webtrees/blob/main/app/Individual.php), with a 100 year cutoff.

## Requirements

- Python 3.6+
- No external dependencies for core functionality
- pandas (optional, for DataFrame examples)

## License

This project is licensed under the GNU General Public License v2.0 - see the [LICENSE](LICENSE) file for details.

## Attribution

This project is derived from [python-gedcom](https://github.com/nickreynke/python-gedcom) by Nicklas Reincke and contributors. The original project provided the foundation for GEDCOM parsing, which has been simplified and focused for specific genealogy data extraction use cases.

Original Copyright (C) 2018-2019 Nicklas Reincke and contributors  
Simplified version Copyright (C) 2025 [mcobtechnology]

## Contributing

This is a simplified, focused library. If you need additional GEDCOM functionality, consider using the full-featured [python-gedcom](https://github.com/nickreynke/python-gedcom) library.

For bug fixes and improvements to the core functionality, feel free to open issues or submit pull requests.