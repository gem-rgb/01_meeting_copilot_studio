use std::collections::HashMap;

const STOPWORDS: &[&str] = &[
    "about",
    "after",
    "again",
    "also",
    "before",
    "could",
    "final",
    "from",
    "have",
    "into",
    "lets",
    "need",
    "note",
    "plan",
    "share",
    "that",
    "this",
    "they",
    "with",
    "will",
    "work",
];

#[derive(Clone, Debug, PartialEq)]
pub struct TranscriptProfile {
    pub line_count: usize,
    pub word_count: usize,
    pub action_line_count: usize,
    pub top_terms: Vec<(String, usize)>,
}

pub fn normalize_transcript_line(line: &str) -> String {
    line.split_whitespace().collect::<Vec<_>>().join(" ")
}

fn tokenize(text: &str) -> impl Iterator<Item = String> + '_ {
    text.split_whitespace().map(|token| {
        token
            .trim_matches(|c: char| !c.is_alphanumeric() && c != '-')
            .to_lowercase()
    })
}

fn is_action_line(text: &str) -> bool {
    let lower = text.to_lowercase();
    lower.starts_with("action:")
        || lower.contains("we need")
        || lower.contains("we should")
        || lower.contains("i will")
        || lower.contains("let's")
        || lower.contains("next step")
}

pub fn keyword_frequency(lines: &[&str], limit: usize) -> Vec<(String, usize)> {
    let mut counts: HashMap<String, usize> = HashMap::new();

    for raw_line in lines {
        let line = normalize_transcript_line(raw_line);
        for token in tokenize(&line) {
            if token.len() <= 4 || STOPWORDS.contains(&token.as_str()) {
                continue;
            }
            *counts.entry(token).or_insert(0) += 1;
        }
    }

    let mut items: Vec<(String, usize)> = counts.into_iter().collect();
    items.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(&b.0)));
    items.truncate(limit);
    items
}

pub fn action_line_count(lines: &[&str]) -> usize {
    lines
        .iter()
        .filter(|line| {
            let normalized = normalize_transcript_line(line);
            !normalized.is_empty() && is_action_line(&normalized)
        })
        .count()
}

pub fn transcript_profile(lines: &[&str]) -> TranscriptProfile {
    let mut line_count = 0;
    let mut word_count = 0;

    for raw_line in lines {
        let line = normalize_transcript_line(raw_line);
        if line.is_empty() {
            continue;
        }

        line_count += 1;
        word_count += line.split_whitespace().count();
    }

    TranscriptProfile {
        line_count,
        word_count,
        action_line_count: action_line_count(lines),
        top_terms: keyword_frequency(lines, 5),
    }
}

pub fn chunk_transcript(lines: &[&str], max_chars: usize) -> Vec<String> {
    let mut chunks = Vec::new();
    let mut current = String::new();
    let limit = max_chars.max(1);

    for raw_line in lines {
        let line = normalize_transcript_line(raw_line);
        if line.is_empty() {
            continue;
        }

        if current.is_empty() {
            current.push_str(&line);
            continue;
        }

        let projected_len = current.len() + 1 + line.len();
        if projected_len <= limit {
            current.push('\n');
            current.push_str(&line);
        } else {
            chunks.push(current);
            current = line;
        }
    }

    if !current.is_empty() {
        chunks.push(current);
    }

    chunks
}

#[cfg(test)]
mod tests {
    use super::{
        action_line_count, chunk_transcript, keyword_frequency, normalize_transcript_line,
        transcript_profile,
    };

    #[test]
    fn normalize_collapses_whitespace() {
        let line = "  Maya   will   share   the draft  ";
        assert_eq!(normalize_transcript_line(line), "Maya will share the draft");
    }

    #[test]
    fn chunk_transcript_respects_character_limit() {
        let lines = [
            "Maya will share the checklist.",
            "Ibrahim will update the rollout draft.",
            "Nia will send the customer note.",
        ];

        let chunks = chunk_transcript(&lines, 48);
        assert_eq!(chunks.len(), 3);
        assert!(chunks[0].contains("checklist"));
    }

    #[test]
    fn keyword_frequency_ranks_repeated_terms_first() {
        let terms = keyword_frequency(
            &[
                "Release checklist is ready.",
                "Release plan is approved.",
                "Release note is shared.",
            ],
            3,
        );

        assert_eq!(terms[0], ("release".to_string(), 3));
    }

    #[test]
    fn transcript_profile_counts_actions_and_words() {
        let profile = transcript_profile(&[
            "Release checklist ready.",
            "Release plan approved.",
            "Action: share the release note.",
        ]);

        assert_eq!(profile.line_count, 3);
        assert_eq!(profile.action_line_count, 1);
        assert_eq!(profile.top_terms[0], ("release".to_string(), 3));
        assert!(action_line_count(&["We need the launch draft."]) >= 1);
    }
}
