# Editoris Melicorum (EMEL)

Editors of Melodies - GSI's music typesetting toolkit

---

![Editoris Melicorum mascot image](./docs/static/edi_melicorum_pic.png "Editoris Melicorum mascot image")

EdiMeli is a digital music typesetting toolkit for music ministries in Catholic parishes. The toolkit can translate traditional hymns from Gregorian notation into standard notation that's legible to the modern choir/musician.

### Examples

Different sheet types for the same hymn:

- [Marian Antiphons (Simple)](./docs/static/marian-antiphons-simple_layout-v0.9.pdf)
- [Marian Antiphons (Solemn)](./docs/static/marian-antiphons-solemn_layout-v0.9.pdf)
- [Marian Hymns](./docs/static/marian-hymns_layout-v0.9.pdf)

## LOCAL USAGE

### `poetry install`

Sets up the project

### `poetry run translate`

Translates all the contents of the `input/` directory, organized by folder.

Finished documents are sent to the `output/` directory, organized with the same folder names that were passed in.

### Setup

#### Requirements

**gabctk** `v240107` -- GABC conversion toolkit  
<https://github.com/jperon/gabctk/blob/master/README-en.md>

**LilyPond** `v2.25.13` -- Digital music typesetting  
<https://lilypond.org/download.html>

#### Suggestions

**Frescobaldi** -- Lilypond viewer and editor

<https://github.com/frescobaldi/frescobaldi/wiki>

## CONFIGURATION

Configurations can be done in `edimeli.config.json`

### gabctk

The `paths` object in the config file looks like:

```json
"paths": {
    "gabctkDirectory": "../gabctk",
    "outputDirectoryLy": "output/ly",
    "outputDirectoryMidi": "output/midi",
    "outputDirectoryPdf": "output/pdf",
    "outputDirectoryXml": "output/xml"
}
```

The `gabctkDirectory` needs to be configured to point to a local instance/clone of `gabctk`. See repo: <https://github.com/jperon/gabctk>

## CONTRIBUTING

Want to contribute to the _Editoris_ project? Shoot an email to `salvador.workshop@gmail.com`

## Notes

- The ``(`)`` symbol in GABC input code causes errors in `gabctk`, and should be removed
