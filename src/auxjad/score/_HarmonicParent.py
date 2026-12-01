import abjad


class _HarmonicParent:
    r"""
    This is the parent class of :class:`auxjad.ArtificialHarmonic` and
    :class:`auxjad.HarmonicNote`. It implements two common properties with
    ``@property`` and ``@setter`` decorators.
    """

    # -------------------------------------- CLASS VARIABLES ---------------------------------------

    # Python does not allow multiple inheritance from classes that both define non-empty __slots__.
    # Since subclasses also inherit from abjad classes (which already have slots), this class
    # defines none. Subclasses declare '_markup', '_direction', etc. in their own __slots__ instead.
    __slots__ = ()

    _CENTRING_LITERALS = (
        r"\once \override TextScript.parent-alignment-X = 0",
        r"\once \override TextScript.self-alignment-X = 0",
    )

    # -------------------------------------- PRIVATE METHODS ---------------------------------------

    def _attach_markup_centring(self) -> None:
        r"""Attaches LilyPond overrides that centre the markup above the note head."""
        for string in self._CENTRING_LITERALS:
            literal = abjad.LilyPondLiteral(string)
            abjad.attach(literal, self)

    def _detach_markup_centring(self) -> None:
        r"""Detaches the LilyPond overrides that centre the markup."""
        for string in self._CENTRING_LITERALS:
            literal = abjad.LilyPondLiteral(string)
            if abjad.get.indicator(self, literal):
                abjad.detach(literal, self)

    # ------------------------------------- PUBLIC PROPERTIES --------------------------------------

    @property
    def direction(self) -> str | abjad.enums.VerticalAlignment:
        r"""The direction of the harmonic note head."""
        return self._direction

    @direction.setter
    def direction(
        self,
        direction: str | abjad.enums.VerticalAlignment,
    ) -> None:
        if direction is not None:
            if not isinstance(direction, (str, abjad.enums.VerticalAlignment)):
                raise TypeError(
                    "'direction' must be 'str', None, or either 'abjad.Up' or 'abjad.Down'"
                )
        self._direction = direction

        # Detaching and reattaching markup to apply new direction
        markup = self._markup
        self.markup = None
        self.markup = markup

    @property
    def markup(self) -> str:
        r"""The markup of the harmonic note head."""
        return self._markup

    @markup.setter
    def markup(
        self,
        markup: str,
    ) -> None:
        if markup is not None:
            if not isinstance(markup, str):
                raise TypeError("'markup' must be 'str'")

            if self._markup_object is not None and abjad.get.indicator(self, self._markup_object):
                abjad.detach(self._markup_object, self)

            self._markup = markup
            self._markup_object = abjad.Markup(
                self._markup,
                direction=self._direction,
            )
            abjad.attach(self._markup_object, self)

            if self._markup_is_centred:
                self._attach_markup_centring()
            else:
                self._detach_markup_centring()

        else:
            if self._markup_object is not None and abjad.get.indicator(self, self._markup_object):
                abjad.detach(self._markup_object, self)
            self._markup = markup
            self._detach_markup_centring()

    @property
    def markup_is_centred(self) -> bool:
        r"""
        Whether the markup above the harmonic note head is horizontally
        centred. LilyPond does not centre markups above note heads by default.
        """
        return self._markup_is_centred

    @markup_is_centred.setter
    def markup_is_centred(
        self,
        markup_is_centred: bool,
    ) -> None:
        if not isinstance(markup_is_centred, bool):
            raise TypeError("'markup_is_centred' must be 'bool'")
        self._markup_is_centred = markup_is_centred
