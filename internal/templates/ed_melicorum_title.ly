\version "2.25.13"

\bookpart {
  \pointAndClickOff

  \header {

    title = \markup \center-column {
      \vspace #12
      \abs-fontsize #26 "TemplateDocTitleLat"
      \vspace #1
      \abs-fontsize #24 \with-color #(x11-color 'grey35) \italic "TemplateDocTitle"
    }

    EngravingCredLat = \markup { excudit EdiMeli, per LilyPond v. #(lilypond-version) }
    EngravingCred = \markup { engraved by EdiMeli, using LilyPond version #(lilypond-version) }

    subsubtitle = \markup \center-column {
      \vspace #12
      \abs-fontsize #14 \EngravingCredLat
      \vspace #0.3
      \abs-fontsize #14 "versio TemplateDocVersionLat"

      \vspace #1
      \abs-fontsize #13 \with-color #(x11-color 'grey35) \italic \EngravingCred
      \vspace #0.3
      \abs-fontsize #13 \with-color #(x11-color 'grey35) \italic "version TemplateDocVersion"
    }
  }

  \markup " "
}
