# Computer Assignment 1 | Hardware Security and Trust 🔐

This repository gathers the files available so far for CA1. The topics include the PRESENT lightweight block cipher, block-cipher modes and error propagation, and an educational implementation of mutual authentication between an RFID tag and a reader.

## Assignment overview 🧭

| Part | Topic | Main files |
| --- | --- | --- |
| Part 1, Question 1 | Implement and decrypt PRESENT with an 80-bit key, examine ECB, CBC, and CTR, and measure error propagation | `part1/present_and_modes.ipynb` and `report/submission-report.pdf` |
| Part 2, Question 2 | Mutual authentication between an RFID reader and tag, run logging, and failure, replay, and man-in-the-middle scenarios | Python scripts and sample logs in `part2/` |
| Assignment statements | The question sheets for Parts 1 and 2 | `assignment/part1.pdf` and `assignment/part2.pdf` |

## Part 1, PRESENT and block-cipher modes 🧩

The notebook implements PRESENT with an 80-bit key in Python. It includes round-key generation, the S-box layer, bit permutation, round-key addition, and encryption and decryption functions. It then examines the ECB, CBC, and CTR modes using the assignment's ciphertext blocks. The notebook flips one ciphertext byte and compares how the resulting error spreads through the decrypted plaintext in each mode.

The two challenge digits used in the ciphertext are sample values so the notebook cells remain runnable. The submission report PDF has also been scrubbed of the student number.

## Part 2, RFID authentication 📡

These scripts simulate local TCP communication between a reader and a tag. The protocol uses a shared key, fresh random numbers, XOR, and SHA-512. The hash function matches the setting used in the original assignment. The personal hard-coded key has been replaced with the `CA1_PSK` environment variable. Set the same value in the terminal sessions for both programs before running them.

| File | Role |
| --- | --- |
| `reader.py` | Reader side. Creates the challenge, checks the tag's response, and logs events. |
| `tag.py` | Tag side. Receives the challenge and performs mutual authentication. |
| `proxy.py` | Local intermediary for modifying or forwarding messages. |
| `tag_mitm.py` | Runs the tag side through the intermediary and logs the message check result. |
| `replay.py` | Attempts to resend messages from an earlier run. |
| `reader.log`, `tag.log`, `tag_mitm.log`, `replay.log` | Sample logs included in the original folder. |
| `proxy.log` | Empty log file included in the original folder. |

### Requirements

- Python 3.10 or later
- Jupyter Notebook or JupyterLab to open the Part 1 notebook
- Part 2 uses only the Python standard library

### Run the reader and tag on Windows

Open the first terminal in the repository root, then start the reader.

```powershell
cd part2
$env:CA1_PSK = "a-shared-local-demo-key"
python reader.py
```

In a second terminal, set the same key from the same folder and start the tag.

```powershell
cd part2
$env:CA1_PSK = "a-shared-local-demo-key"
python tag.py
```

On Linux or macOS, set the value in the terminal where you run the program.

```bash
cd part2
export CA1_PSK="a-shared-local-demo-key"
python3 reader.py
```

Repeat this in a separate terminal for the tag, using the same value. Authentication can succeed when both sides use the same key. To try an incorrect-key scenario, change the value on one side only.

### Run the notebook

Open `part1/present_and_modes.ipynb` in Jupyter and run the cells in order. `report/submission-report.pdf` is the submitted report included with the original solution, with the student number removed from this copy.

## Port configuration for the proxy and replay scenarios ⚙️

The Python files preserve the configuration from the submitted solution, and their ports do not line up. For example, `reader.py` listens on port 50000, `tag_mitm.py` connects to port 65433, and `replay.py` uses port 65432. In `proxy.py`, both `READER_PORT` and `PROXY_PORT` are set to 65433. Before running the proxy or replay scenarios, coordinate the client and server port settings for the intended scenario. The included logs are snapshots of runs recorded in the original folder.

This code is intended for coursework and local simulation. It is not a production-ready RFID security implementation.

## Repository structure 📁

```text
CA1-GitHub/
├── README.md
├── LICENSE
├── .gitignore
├── assignment/
│   ├── part1.pdf
│   └── part2.pdf
├── part1/
│   └── present_and_modes.ipynb
├── part2/
│   ├── reader.py
│   ├── tag.py
│   ├── proxy.py
│   ├── tag_mitm.py
│   ├── replay.py
│   └── *.log
└── report/
    └── submission-report.pdf
```

The PRESENT research paper supplied with the source folder has not been copied into this repository. Access the paper through the [IACR archive PDF](https://www.iacr.org/archive/ches2007/47270450/47270450.pdf) or its [DOI, 10.1007/978-3-540-74735-2_31](https://doi.org/10.1007/978-3-540-74735-2_31).

## License and file rights 📜

The code and text written for this repository are provided under the MIT License. The complete license text is in `LICENSE`. The assignment sheets in `assignment/` are educational materials included from the source folder. The MIT License for this repository does not replace their original copyright terms. The PRESENT paper is linked above and is not redistributed here.

## Personal information 🔒

The student number has been removed from the filenames, notebook, authentication scripts, and the report PDF in this repository. Hard-coded keys based on that number have been replaced with the `CA1_PSK` environment variable. The original source folders were left unchanged.
