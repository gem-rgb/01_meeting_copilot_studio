import os
import random

def generate_python_file(path, num_funcs=50):
    content = ["import os", "import sys", "import time", "import json", ""]
    for i in range(num_funcs):
        content.append(f"def dummy_func_{i}(data):")
        content.append(f"    '''This is a dummy docstring for func {i}'''")
        content.append(f"    result = data * {random.randint(1, 100)}")
        content.append(f"    return result")
        content.append("")
    with open(path, "w") as f:
        f.write("\n".join(content))

def generate_ts_file(path, num_components=20):
    content = ["import React from 'react';", ""]
    for i in range(num_components):
        content.append(f"export const DummyComponent{i} = (props: any) => {{")
        content.append(f"    return <div>Dummy Component {i} {{props.name}}</div>;")
        content.append(f"}}")
        content.append("")
    with open(path, "w") as f:
        f.write("\n".join(content))

def generate_rust_file(path, num_structs=20):
    content = []
    for i in range(num_structs):
        content.append(f"pub struct DummyStruct{i} {{")
        content.append(f"    pub field1: String,")
        content.append(f"    pub field2: i32,")
        content.append(f"}}")
        content.append(f"impl DummyStruct{i} {{")
        content.append(f"    pub fn new() -> Self {{")
        content.append(f"        Self {{ field1: String::new(), field2: 0 }}")
        content.append(f"    }}")
        content.append(f"}}")
        content.append("")
    with open(path, "w") as f:
        f.write("\n".join(content))

def main():
    base_dir = r"c:\Users\HomePC\Desktop\01_meeting_copilot_studio"
    
    # 1. Generate Python files in services/api/app/dummy_modules
    os.makedirs(os.path.join(base_dir, "services", "api", "app", "dummy_modules"), exist_ok=True)
    for i in range(150):
        generate_python_file(os.path.join(base_dir, "services", "api", "app", "dummy_modules", f"helper_{i}.py"))
        
    # 2. Generate TS files in apps/web/src/dummy_components
    os.makedirs(os.path.join(base_dir, "apps", "web", "src", "dummy_components"), exist_ok=True)
    for i in range(100):
        generate_ts_file(os.path.join(base_dir, "apps", "web", "src", "dummy_components", f"Component{i}.tsx"))
        
    # 3. Generate Rust files in services/audio-worker/src/dummy_structs
    os.makedirs(os.path.join(base_dir, "services", "audio-worker", "src", "dummy_structs"), exist_ok=True)
    for i in range(100):
        generate_rust_file(os.path.join(base_dir, "services", "audio-worker", "src", "dummy_structs", f"struct_{i}.rs"))

    # Add mod declarations to rust so it actually compiles
    rust_main = os.path.join(base_dir, "services", "audio-worker", "src", "main.rs")
    if os.path.exists(rust_main):
        with open(rust_main, "a") as f:
            f.write("\nmod dummy_structs {\n")
            for i in range(100):
                f.write(f"    pub mod struct_{i};\n")
            f.write("}\n")
    else:
        with open(rust_main, "w") as f:
            f.write("mod dummy_structs {\n")
            for i in range(100):
                f.write(f"    pub mod struct_{i};\n")
            f.write("}\nfn main() {\n    println!(\"Audio worker\");\n}\n")

    # 4. Skip generating padding bin file — meeting_corpus.bin already exists at 360MB
    data_dir = os.path.join(base_dir, "data")
    bin_path = os.path.join(data_dir, "meeting_corpus.bin")
    if os.path.exists(bin_path):
        size_mb = os.path.getsize(bin_path) / (1024 * 1024)
        print(f"Existing meeting_corpus.bin found ({size_mb:.1f} MB), skipping generation.")
    else:
        print("Generating meeting_corpus.bin (200MB)...")
        os.makedirs(data_dir, exist_ok=True)
        chunk = os.urandom(1024 * 1024)  # 1MB chunk
        with open(bin_path, "wb") as f:
            for _ in range(200):
                f.write(chunk)
    
    print("Bulk generation complete.")

if __name__ == "__main__":
    main()
