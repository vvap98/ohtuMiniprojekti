VIITETYYPIT = {
    "article": {
        "pakolliset": ["author", "title", "journal", "year"],
        "valinnaiset": ["volume", "number", "pages", "month", "note"],
    },
    "book": {
        "pakolliset": ["author", "title", "publisher", "year"],
        "valinnaiset": ["volume", "series", "address", "edition", "month", "note"],
    },
    "booklet": {
        "pakolliset": ["title"],
        "valinnaiset": ["author", "howpublished", "address", "month", "year", "note"],
    },
    "conference": {
        "pakolliset": ["author", "title", "booktitle", "year"],
        "valinnaiset": ["editor", "volume", "series", "pages", "address",
                        "month", "organization", "publisher", "note"],
    },
    "inbook": {
        "pakolliset": ["author", "title", "chapter", "publisher", "year"],
        "valinnaiset": ["volume", "series", "address", "edition", "month",
                        "pages", "note"],
    },
    "incollection": {
        "pakolliset": ["author", "title", "booktitle", "publisher", "year"],
        "valinnaiset": ["editor", "volume", "series", "chapter", "pages",
                        "address", "edition", "month", "note"],
    },
    "inproceedings": {
        "pakolliset": ["author", "title", "booktitle", "year"],
        "valinnaiset": ["editor", "volume", "series", "pages", "address",
                        "month", "organization", "publisher", "note"],
    },
    "manual": {
        "pakolliset": ["title"],
        "valinnaiset": ["author", "organization", "address", "edition",
                        "month", "year", "note"],
    },
    "mastersthesis": {
        "pakolliset": ["author", "title", "school", "year"],
        "valinnaiset": ["address", "month", "note"],
    },
    "misc": {
        "pakolliset": [],
        "valinnaiset": ["author", "title", "howpublished", "month", "year", "note"],
    },
    "phdthesis": {
        "pakolliset": ["author", "title", "school", "year"],
        "valinnaiset": ["address", "month", "note"],
    },
    "proceedings": {
        "pakolliset": ["title", "year"],
        "valinnaiset": ["editor", "volume", "series", "address", "month",
                        "publisher", "organization", "note"],
    },
    "techreport": {
        "pakolliset": ["author", "title", "institution", "year"],
        "valinnaiset": ["type", "number", "address", "month", "note"],
    },
    "unpublished": {
        "pakolliset": ["author", "title", "note"],
        "valinnaiset": ["month", "year"],
    },
}