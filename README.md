# Tristanian Translator

A Python translator from Standard American English to **Tristan da Cunha English (Tristanian)** — the unique dialect spoken on the world's most remote inhabited archipelago.

## About Tristanian

Tristanian is the English dialect of Tristan da Cunha, a volcanic island group in the South Atlantic with ~260 residents. Due to extreme isolation since the early 1800s, it has developed distinctive features:

### Phonology
- **H-insertion**: Initial vowels gain /h/ — *island* → *hiland*, *apples* → *happles*
- **Glottal stops**: Medial /t, d/ become glottal — *bottle* → *bo'le*, *button* → *bu'on*
- **Devoicing**: /z/ → /s/ medially and finally — *season* → *seas-on*, *television* → *televishon*
- **Monophthongization**: FACE vowel /eɪ/ → [eː] — *face* → *fe:s*, *base* → *be:s*
- **Non-rhotic with linking/intrusive /r/**

### Grammar
- **No plural after numerals**: *five pound*, *two man*, *four street*, *ten finger*
- **Dual 2nd person plural**: *y'all* (general), *you's* (specific group)
- **Simplified verbs**: No 3rd person -s — *she sing*, *he go*, *it work*
- **'Them' as definite determiner**: *them days*, *them people*, *them times*
- **Double comparatives**: *more better*, *more easier*
- **Double negation**: *nobody never come out*, *he never done nothing*
- **No subject-aux inversion in questions**: *Where you going?*, *Where they is?*
- **Uninflected verbs in place names**: *Down-where-the-Goat-jump-off*, *Ridge-where-the-Minister-land-his-things*

### Vocabulary
- *the village* = Edinburgh of the Seven Seas (sole settlement)
- *fishing up* = going out to sea to fish
- *the Base* = administrative/communal centre
- *down on the island* = main inhabited area
- *islander talk* = metalinguistic term for their speech

## Installation

```bash
# No dependencies beyond Python standard library
python3 tristeng_translator.py --help
```

## Usage

### Graphical Interface (GUI)

Run the desktop application:

```bash
python3 tristeng_gui.py
```

The GUI provides:
- **Input area** with file loading, character count, and placeholder text
- **Options** for phonological spelling (h-insertion, glottal stops, devoicing, monophthongization)
- **One-click translation** with progress feedback
- **Output area** with copy/save buttons, monospace font for readability
- **Place name generator** (🏝 button) for Tristanian toponyms like "Down-where-the-Goat-jump-off"
- **Swap button** to exchange input/output for reverse translation
- **Keyboard shortcuts**: Ctrl+Enter (translate), Ctrl+S (save), Ctrl+C (copy), Ctrl+O (load), F5 (generate toponym)

### Command Line

```bash
# Translate text from arguments
python3 tristeng_translator.py "She sings real good. Where are you going?"

# Translate from file
python3 tristeng_translator.py -f input.txt

# Translate from stdin
echo "Five pounds for two men" | python3 tristeng_translator.py

# Skip phonological spelling (grammar/vocab only)
python3 tristeng_translator.py --no-phonology "She sings real good."

# Generate a Tristanian place name
python3 tristeng_translator.py --toponym
python3 tristeng_translator.py --toponym Goat

# Run demonstration
python3 tristeng_translator.py --demo
```

### As a Module

```python
from tristeng_translator import TristanianTranslator

translator = TristanianTranslator()

# Basic translation
text = "She sings real good. Where are you going?"
result = translator.translate(text)
# "She sing real good. Where you are going?"

# Translation without phonological spelling
result = translator.translate(text, apply_phonology=False)
# "She sing real good. Where you are going?"

# Batch translation
sentences = ["Five pounds for two men", "They never eat much those days"]
results = translator.batch_translate(sentences)
# ["Five pound for two man", "They never eat much them days"]

# Generate place names
print(translator.generate_toponym())          # e.g., "Down-where-the-Goat-jump-off"
print(translator.generate_toponym("Minister")) # e.g., "Down-where-the-Minister-jump-off"
```

## Example Translations

| Standard American English | Tristanian |
|---------------------------|------------|
| "We never used to have much trouble those days." | "We never used to have much trouble them days." |
| "She sings real good." | "She sing real good." |
| "Where are you going?" | "Where you are going?" |
| "Five pounds for two men and four streets." | "Five pound for two man and four street." |
| "Nobody never comes out or nothing." | "Nobody never comes hout or nothing." |
| "I like that more better." | "I like that more better." |
| "The settlement is called Edinburgh of the Seven Seas." | "the village is called the village." |
| "You all should come visit the village." | "y'all should come visit the village." |

## Linguistic Sources

Based on research by:
- **Arne Zettersten** — *The English of Tristan da Cunha* (1969)
- **Daniel Schreier** — *Tristan da Cunha English* (various papers)
- **AlphaLinguist** — *Tristanian: The Unique English Dialect of Tristan da Cunha* (2026)
- **Languages of the World** — *Tristan da Cunha English* (geolinguistics)

## Notes

- The translator applies rules in order: vocabulary → grammar → phonology
- Phonological spelling is an orthographic representation of pronunciation features
- Some rules are approximations; Tristanian exists on a continuum from broad vernacular to standard English
- Islanders code-switch to standard English with outsiders

## License

MIT License — Feel free to use and modify.