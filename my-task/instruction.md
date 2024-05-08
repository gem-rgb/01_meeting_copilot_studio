We have a bug in the meeting analytics module. Transcript lines containing decision-related words like "approved", "confirmed", or "settled" should be classified with the label "decision" in the meeting timeline. However, they are incorrectly being classified as "note" instead.

Please fix the logic so that lines containing decision hints are correctly classified as "decision" in the timeline output.
