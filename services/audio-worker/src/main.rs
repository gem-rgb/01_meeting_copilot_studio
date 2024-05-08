use meeting_copilot_audio_worker::{
    chunk_transcript, normalize_transcript_line, transcript_profile,
};
use std::env;
use std::io::{self, Read};

fn main() {
    let max_chars = env::args()
        .nth(1)
        .and_then(|value| value.parse::<usize>().ok())
        .unwrap_or(120);

    let mut input = String::new();
    if let Err(error) = io::stdin().read_to_string(&mut input) {
        eprintln!("failed to read transcript input: {error}");
        std::process::exit(1);
    }

    let normalized: Vec<String> = input.lines().map(normalize_transcript_line).collect();
    let line_refs: Vec<&str> = normalized.iter().map(String::as_str).collect();
    let profile = transcript_profile(&line_refs);

    println!("lines: {}", profile.line_count);
    println!("words: {}", profile.word_count);
    println!("action_lines: {}", profile.action_line_count);
    for (term, count) in &profile.top_terms {
        println!("term {} {}", term, count);
    }

    let chunks = chunk_transcript(&line_refs, max_chars);

    for (index, chunk) in chunks.iter().enumerate() {
        println!("chunk {}:", index + 1);
        println!("{chunk}");
    }
}

mod dummy_structs {
    pub mod struct_0;
    pub mod struct_1;
    pub mod struct_2;
    pub mod struct_3;
    pub mod struct_4;
    pub mod struct_5;
    pub mod struct_6;
    pub mod struct_7;
    pub mod struct_8;
    pub mod struct_9;
    pub mod struct_10;
    pub mod struct_11;
    pub mod struct_12;
    pub mod struct_13;
    pub mod struct_14;
    pub mod struct_15;
    pub mod struct_16;
    pub mod struct_17;
    pub mod struct_18;
    pub mod struct_19;
    pub mod struct_20;
    pub mod struct_21;
    pub mod struct_22;
    pub mod struct_23;
    pub mod struct_24;
    pub mod struct_25;
    pub mod struct_26;
    pub mod struct_27;
    pub mod struct_28;
    pub mod struct_29;
    pub mod struct_30;
    pub mod struct_31;
    pub mod struct_32;
    pub mod struct_33;
    pub mod struct_34;
    pub mod struct_35;
    pub mod struct_36;
    pub mod struct_37;
    pub mod struct_38;
    pub mod struct_39;
    pub mod struct_40;
    pub mod struct_41;
    pub mod struct_42;
    pub mod struct_43;
    pub mod struct_44;
    pub mod struct_45;
    pub mod struct_46;
    pub mod struct_47;
    pub mod struct_48;
    pub mod struct_49;
    pub mod struct_50;
    pub mod struct_51;
    pub mod struct_52;
    pub mod struct_53;
    pub mod struct_54;
    pub mod struct_55;
    pub mod struct_56;
    pub mod struct_57;
    pub mod struct_58;
    pub mod struct_59;
    pub mod struct_60;
    pub mod struct_61;
    pub mod struct_62;
    pub mod struct_63;
    pub mod struct_64;
    pub mod struct_65;
    pub mod struct_66;
    pub mod struct_67;
    pub mod struct_68;
    pub mod struct_69;
    pub mod struct_70;
    pub mod struct_71;
    pub mod struct_72;
    pub mod struct_73;
    pub mod struct_74;
    pub mod struct_75;
    pub mod struct_76;
    pub mod struct_77;
    pub mod struct_78;
    pub mod struct_79;
    pub mod struct_80;
    pub mod struct_81;
    pub mod struct_82;
    pub mod struct_83;
    pub mod struct_84;
    pub mod struct_85;
    pub mod struct_86;
    pub mod struct_87;
    pub mod struct_88;
    pub mod struct_89;
    pub mod struct_90;
    pub mod struct_91;
    pub mod struct_92;
    pub mod struct_93;
    pub mod struct_94;
    pub mod struct_95;
    pub mod struct_96;
    pub mod struct_97;
    pub mod struct_98;
    pub mod struct_99;
}
