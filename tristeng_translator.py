#!/usr/bin/env python3
"""
Tristan da Cunha English (Tristanian) Translator
Translates from Standard American English to Tristanian dialect.

Key features of Tristanian:
- Phonology: h-insertion, glottal stops, devoicing /z/→/s/, monophthongization
- Grammar: no plural after numerals, dual 2pl pronouns (y'all/you's),
           simplified verbs, 'them' as definite determiner, double comparatives/negation,
           no inversion in questions, uninflected verbs in place names
- Vocabulary: local terms for places, activities, descriptive toponyms
"""

import re
import sys
from typing import List, Tuple, Pattern


class TristanianTranslator:
    """Translates Standard American English to Tristan da Cunha English (Tristanian)."""

    def __init__(self):
        # Vocabulary substitutions (word-level)
        self.vocab_rules: List[Tuple[Pattern, str]] = [
            # Settlement references
            (re.compile(r'\b(?:the\s+)?settlement\b', re.IGNORECASE), 'the village'),
            (re.compile(r'\bEdinburgh\s+of\s+the\s+Seven\s+Seas\b', re.IGNORECASE), 'the village'),

            # Activity terms
            (re.compile(r'\bfishing\s+(?:up|out)\b', re.IGNORECASE), 'fishing up'),
            (re.compile(r'\bgoing\s+(?:out\s+to\s+sea|fishing)\b', re.IGNORECASE), 'fishing up'),

            # Location terms
            (re.compile(r'\bdown\s+on\s+the\s+island\b', re.IGNORECASE), 'down on the island'),
            (re.compile(r'\bmain\s+(?:inhabited\s+)?area\b', re.IGNORECASE), 'down on the island'),
            (re.compile(r'\bthe\s+Base\b', re.IGNORECASE), 'the Base'),

            # Metalinguistic
            (re.compile(r'\b(?:our\s+)?dialect\b', re.IGNORECASE), 'islander talk'),
            (re.compile(r'\bTristanian\b', re.IGNORECASE), 'islander talk'),

            # Common words with local pronunciation hints (orthographic representation)
            (re.compile(r'\bisland\b', re.IGNORECASE), 'hiland'),
            (re.compile(r'\bapples?\b', re.IGNORECASE), 'happles'),
            (re.compile(r'\bpeople\b', re.IGNORECASE), 'peepul'),
            (re.compile(r'\btelevision\b', re.IGNORECASE), 'televishon'),
            (re.compile(r'\bseason\b', re.IGNORECASE), 'seas-on'),
        ]

        # Grammar transformation rules (applied in order)
        self.grammar_rules: List[Tuple[Pattern, str]] = [
            # Double comparatives: "more better", "more easier", etc.
            (re.compile(r'\bmore\s+(better|worse|easier|harder|faster|slower|bigger|smaller|older|younger)\b', re.IGNORECASE),
             r'more \1'),

            # Double negation patterns
            (re.compile(r'\b(nobody|no one|nothing|nowhere|never)\s+(?:didn\'t|did not|don\'t|doesn\'t|won\'t|wouldn\'t|can\'t|cannot)\b', re.IGNORECASE),
             r'\1 never'),
            (re.compile(r'\b(he|she|it|they|we|you|I)\s+(didn\'t|did not|don\'t|doesn\'t|haven\'t|hasn\'t|hadn\'t|won\'t|wouldn\'t|can\'t|cannot)\s+(?:do|done)\s+(anything|nothing)\b', re.IGNORECASE),
             r'\1 never done nothing'),
            (re.compile(r'\b(he|she|it|they|we|you|I)\s+never\s+(did|done)\s+(anything|something)\b', re.IGNORECASE),
             r'\1 never done nothing'),

            # "Them" as definite determiner (replaces "those")
            (re.compile(r'\bthose\s+(days|people|times|things|ones|years|weeks|months)\b', re.IGNORECASE),
             r'them \1'),

            # No plural after numerals (two man, five pound, ten finger) - handles both digits and written numbers
            (re.compile(r'\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand)\s+(men|man|women|woman|people|person|children|child|feet|foot|teeth|tooth|mice|mouse|geese|goose|oxen|ox)\b', re.IGNORECASE),
             lambda m: f'{m.group(0).split()[0]} {self._singularize_irregular(m.group(1))}'),
            (re.compile(r'\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand)\s+(pounds?|dollars?|miles?|years?|weeks?|days?|hours?|minutes?|seconds?|inches?|feet|yards?|acres?|tons?|stones?|pints?|quarts?|gallons?)\b', re.IGNORECASE),
             lambda m: f'{m.group(0).split()[0]} {m.group(1).rstrip("s")}'),
            (re.compile(r'\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand)\s+(streets?|roads?|houses?|buildings?|rooms?|doors?|windows?|fingers?|toes?|eyes?|ears?|hands?|legs?|arms?)\b', re.IGNORECASE),
             lambda m: f'{m.group(0).split()[0]} {m.group(1).rstrip("s")}'),

            # Simplified verbal morphology (3rd person singular -s dropped)
            (re.compile(r'\b(he|she|it|the\s+\w+)\s+(sees?|knows?|goes?|does?|has?|says?|makes?|takes?|comes?|gets?|gives?|finds?|thinks?|tells?|works?|lives?|plays?|runs?|walks?|talks?|sings?|reads?|writes?|eats?|drinks?|sleeps?|wakes?|sits?|stands?|looks?|listens?|watches?|waits?|stops?|starts?|opens?|closes?|changes?|moves?|turns?)\b', re.IGNORECASE),
             lambda m: f'{m.group(1)} {self._strip_s(m.group(2))}'),

            # "y'all" and "you's" for 2nd person plural
            (re.compile(r'\byou\s+(?:all|guys|folks|people)\b', re.IGNORECASE), 'y\'all'),
            (re.compile(r'\byou\s+(?:are|were)\s+(?:all|guys|folks)\b', re.IGNORECASE), 'you\'s'),
            (re.compile(r'\byou\s+lot\b', re.IGNORECASE), 'you\'s'),

            # No subject-aux inversion in questions: "Where you going?" "Where they is?"
            (re.compile(r'\b(where|what|when|who|why|how)\s+(is|are|was|were|do|does|did|can|could|will|would|should|have|has|had)\s+(you|he|she|it|we|they|the\s+\w+)\b', re.IGNORECASE),
             lambda m: f'{m.group(1)} {m.group(3)} {m.group(2)}'),

            # Uninflected verbs in descriptive place names (Down-where-the-X-verb)
            (re.compile(r'\b(Down-where-the|Down-by-the|The-Ridge-where-the|Below-the|By-the)-(\w+)-(?:jumps?|lands?|runs?|walks?|sits?|stands?|falls?|flies?|swims?|climbs?|drops?)\b', re.IGNORECASE),
             lambda m: f'{m.group(1)}-{m.group(2)}-{self._strip_s(m.group(3))}'),
        ]

        # Phonological spelling rules (orthographic representation of pronunciation)
        self.phono_rules: List[Tuple[Pattern, str]] = [
            # h-insertion before initial vowels (especially i-, a-) - only at word boundaries
            (re.compile(r'\b(island|apples?)\b', re.IGNORECASE),
             lambda m: 'h' + m.group(1)),
            (re.compile(r'\b(up|on|in|at|out|over|under|after|before)\b', re.IGNORECASE),
             lambda m: 'h' + m.group(1) if m.group(1)[0].lower() in 'aeiou' else m.group(1)),

            # Devoicing: /z/ -> /s/ medially and finally (orthographic representation)
            (re.compile(r'([aeiou])s([aeiou])', re.IGNORECASE), r'\1s\2'),  # already voiceless
            (re.compile(r'([aeiou])z([aeiou])', re.IGNORECASE), r'\1s\2'),  # voiced to voiceless
            (re.compile(r'z\b', re.IGNORECASE), 's'),  # final z to s
            (re.compile(r'([^s])s\b', re.IGNORECASE), r'\1s'),  # ensure final s is voiceless

            # Glottal stops in medial position (t, d -> ')
            (re.compile(r'(?<=[aeiou])t(?=[aeiou])', re.IGNORECASE), "'"),
            (re.compile(r'(?<=[aeiou])d(?=[aeiou])', re.IGNORECASE), "'"),

            # Monophthongization of FACE vowel (ai -> a:)
            (re.compile(r'(?<=[bcdfghjklmnpqrstvwxyz])ai(?=[bcdfghjklmnpqrstvwxyz])', re.IGNORECASE), 'a'),
            (re.compile(r'\bai\b', re.IGNORECASE), 'a'),
        ]

        # Place name patterns for generating Tristanian toponyms
        self.toponym_prefixes = [
            'Down-where-the', 'Down-by-the', 'The-Ridge-where-the',
            'Below-the', 'By-the', 'Up-where-the', 'Over-where-the'
        ]

        self.toponym_verbs = [
            'jump-off', 'land-his-things', 'sit-down', 'fall-down',
            'run-past', 'walk-by', 'stop-here', 'turn-round'
        ]

    def _strip_s(self, verb: str) -> str:
        """Remove trailing 's' from verb for 3rd person singular simplification."""
        if verb.endswith('es'):
            return verb[:-2]
        elif verb.endswith('s') and not verb.endswith('ss'):
            return verb[:-1]
        return verb

    def _singularize_irregular(self, noun: str) -> str:
        """Convert irregular plurals to singular for numeral constructions."""
        irregulars = {
            'men': 'man', 'women': 'woman', 'people': 'person', 'children': 'child',
            'feet': 'foot', 'teeth': 'tooth', 'mice': 'mouse', 'geese': 'goose', 'oxen': 'ox',
            'man': 'man', 'woman': 'woman', 'person': 'person', 'child': 'child',
            'foot': 'foot', 'tooth': 'tooth', 'mouse': 'mouse', 'goose': 'goose', 'ox': 'ox',
        }
        return irregulars.get(noun.lower(), noun)

    def translate(self, text: str, apply_phonology: bool = True) -> str:
        """
        Translate Standard American English to Tristanian.

        Args:
            text: Input text in Standard American English
            apply_phonology: Whether to apply phonological spelling changes

        Returns:
            Translated text in Tristanian
        """
        result = text

        # Apply vocabulary substitutions first
        for pattern, replacement in self.vocab_rules:
            result = pattern.sub(replacement, result)

        # Apply grammar transformations
        for pattern, replacement in self.grammar_rules:
            if callable(replacement):
                result = pattern.sub(replacement, result)
            else:
                result = pattern.sub(replacement, result)

        # Apply phonological spelling if requested
        if apply_phonology:
            for pattern, replacement in self.phono_rules:
                if callable(replacement):
                    result = pattern.sub(replacement, result)
                else:
                    result = pattern.sub(replacement, result)

        return result

    def generate_toponym(self, feature: str = None) -> str:
        """Generate a Tristanian-style descriptive place name."""
        import random
        prefix = random.choice(self.toponym_prefixes)
        verb_phrase = random.choice(self.toponym_verbs)
        if feature:
            return f'{prefix}-{feature}-{verb_phrase}'
        return f'{prefix}-Goat-{verb_phrase}'

    def batch_translate(self, texts: List[str], apply_phonology: bool = True) -> List[str]:
        """Translate multiple texts."""
        return [self.translate(text, apply_phonology) for text in texts]


def main():
    """Command-line interface for the translator."""
    import argparse

    parser = argparse.ArgumentParser(
        description='Translate Standard American English to Tristan da Cunha English (Tristanian)'
    )
    parser.add_argument('text', nargs='*', help='Text to translate (or read from stdin)')
    parser.add_argument('-f', '--file', help='Read text from file')
    parser.add_argument('--no-phonology', action='store_true',
                        help='Skip phonological spelling changes')
    parser.add_argument('--toponym', action='store_true',
                        help='Generate a Tristanian place name instead')
    parser.add_argument('--demo', action='store_true',
                        help='Run demonstration with example sentences')

    args = parser.parse_args()

    translator = TristanianTranslator()

    if args.demo:
        demo_sentences = [
            "We never used to have much trouble those days.",
            "People work hard on the island.",
            "When the volcano came up in '61, we all had to go to England.",
            "She sings real good.",
            "Where are you going?",
            "Five pounds for two men and four streets.",
            "Nobody never comes out or nothing.",
            "I like that more better.",
            "They never eat much those days.",
            "The settlement is called Edinburgh of the Seven Seas.",
            "We go fishing up every morning.",
            "Where is the television?",
            "You all should come visit the village.",
        ]
        print("=== Tristanian Translation Demo ===\n")
        for sent in demo_sentences:
            translated = translator.translate(sent)
            print(f"SAE: {sent}")
            print(f"TRI: {translated}\n")
        return

    if args.toponym:
        print(translator.generate_toponym())
        return

    if args.file:
        with open(args.file, 'r') as f:
            text = f.read()
    elif args.text:
        text = ' '.join(args.text)
    else:
        # Read from stdin
        text = sys.stdin.read()

    if text.strip():
        translated = translator.translate(text, apply_phonology=not args.no_phonology)
        print(translated)


if __name__ == '__main__':
    main()