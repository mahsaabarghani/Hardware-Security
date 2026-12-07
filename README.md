# Hardware Security and Trust — Computer Assignments 🔐

This repository collects the Hardware Security and Trust course assignments. Each CA has its own directory so later assignments can be added alongside the existing work. The current directory is `CA1/`, which covers the PRESENT lightweight block cipher, block-cipher modes and error propagation, and an educational implementation of mutual authentication between an RFID tag and a reader.

## CA1 assignment overview 🧭

| Part | Topic | Main files |
| --- | --- | --- |
| Part 1, Question 1 | Implement and decrypt PRESENT with an 80-bit key, examine ECB, CBC, and CTR, and measure error propagation | `CA1/part1/present_and_modes.ipynb` and `CA1/report/submission-report.pdf` |
| Part 2, Question 2 | Mutual authentication between an RFID reader and tag, run logging, and failure, replay, and man-in-the-middle scenarios | Python scripts and sample logs in `CA1/part2/` |
| Assignment statements | The question sheets for Parts 1 and 2 | `CA1/assignment/part1.pdf` and `CA1/assignment/part2.pdf` |

## Part 1, PRESENT and block-cipher modes 🧩

The notebook implements PRESENT with an 80-bit key in Python. It includes round-key generation, the S-box layer, bit permutation, round-key addition, and encryption and decryption functions. It then examines the ECB, CBC, and CTR modes using the assignment's ciphertext blocks. The notebook flips one ciphertext byte and compares how the resulting error spreads through the decrypted plaintext in each mode.

The two challenge digits used in the ciphertext are sample values so the notebook cells remain runnable. The submission report PDF has also been scrubbed of the student number.

## Part 2, RFID authentication 📡

These scripts simulate local TCP communication between a reader and a tag. The protocol uses a shared key, fresh random numbers, XOR, and SHA-512. The hash function matches the setting used in the original assignment. The personal hard-coded key has been replaced with the `CA1_PSK` environment variable. Set the same value in the terminal sessions for both programs before running them.

| File | Role |
| --- | --- |
| `CA1/part2/reader.py` | Reader side. Creates the challenge, checks the tag's response, and logs events. |
| `CA1/part2/tag.py` | Tag side. Receives the challenge and performs mutual authentication. |
| `CA1/part2/proxy.py` | Local intermediary for modifying or forwarding messages. |
| `CA1/part2/tag_mitm.py` | Runs the tag side through the intermediary and logs the message check result. |
| `CA1/part2/replay.py` | Attempts to resend messages from an earlier run. |
| `CA1/part2/reader.log`, `CA1/part2/tag.log`, `CA1/part2/tag_mitm.log`, `CA1/part2/replay.log` | Sample logs included in the original folder. |
| `CA1/part2/proxy.log` | Empty log file included in the original folder. |

### Requirements

- Python 3.10 or later
- Jupyter Notebook or JupyterLab to open the Part 1 notebook
- Part 2 uses only the Python standard library

### Run the reader and tag on Windows

Open the first terminal in the repository root, then start the reader.

```powershell
cd CA1/part2
$env:CA1_PSK = "a-shared-local-demo-key"
python reader.py
```

In a second terminal, set the same key from the same folder and start the tag.

```powershell
cd CA1/part2
$env:CA1_PSK = "a-shared-local-demo-key"
python tag.py
```

On Linux or macOS, set the value in the terminal where you run the program.

```bash
cd CA1/part2
export CA1_PSK="a-shared-local-demo-key"
python3 reader.py
```

Repeat this in a separate terminal for the tag, using the same value. Authentication can succeed when both sides use the same key. To try an incorrect-key scenario, change the value on one side only.

### Run the notebook

Open `CA1/part1/present_and_modes.ipynb` in Jupyter and run the cells in order. `CA1/report/submission-report.pdf` is the submitted report included with the original solution, with the student number removed from this copy.

## Port configuration for the proxy and replay scenarios ⚙️

The Python files preserve the configuration from the submitted solution, and their ports do not line up. For example, `CA1/part2/reader.py` listens on port 50000, `CA1/part2/tag_mitm.py` connects to port 65433, and `CA1/part2/replay.py` uses port 65432. In `CA1/part2/proxy.py`, both `READER_PORT` and `PROXY_PORT` are set to 65433. Before running the proxy or replay scenarios, coordinate the client and server port settings for the intended scenario. The included logs are snapshots of runs recorded in the original folder.

This code is intended for coursework and local simulation. It is not a production-ready RFID security implementation.

## Repository structure 📁

```text
CA-Assignments/
├── README.md
└── CA1/
    ├── .gitignore
    ├── LICENSE
    ├── assignment/
    ├── part1/
    ├── part2/
    └── report/
```

The PRESENT research paper supplied with the source folder has not been copied into this repository. Access the paper through the [IACR archive PDF](https://www.iacr.org/archive/ches2007/47270450/47270450.pdf) or its [DOI, 10.1007/978-3-540-74735-2_31](https://doi.org/10.1007/978-3-540-74735-2_31).

## License and file rights 📜

The code and text written for this repository are provided under the MIT License. The complete license text is in [`CA1/LICENSE`](CA1/LICENSE). The assignment sheets in `CA1/assignment/` are educational materials included from the source folder. The MIT License for this repository does not replace their original copyright terms. The PRESENT paper is linked above and is not redistributed here.

## Personal information 🔒

The student number has been removed from the filenames, notebook, authentication scripts, and the report PDF in this repository. Hard-coded keys based on that number have been replaced with the `CA1_PSK` environment variable. The original source folders were left unchanged.
