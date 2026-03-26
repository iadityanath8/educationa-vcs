# 🧠 ToyVCS — A Minimal Version Control System in One File

> Built from scratch to understand how version control systems like Git actually work.

---

## 🚀 About

**ToyVCS** is a lightweight, single-file version control system written in Python.

It’s not meant to replace Git — it’s built to **learn the core ideas behind version control**, such as:

* Tracking files
* Creating snapshots (commits)
* Restoring previous states
* Understanding how history works

---

## ✨ Features

* 📂 Track files and directories (`.` supported)
* 💾 Snapshot-based commits
* 🔁 Restore project state using:

  * Commit hash
  * Commit name
* 📜 View commit history
* 🌱 Simple and easy-to-read implementation

---

## 🛠️ Commands

```bash
# Add files or directories for tracking
_add(*entries)

# Create a commit
_commit(message, name)

# Restore using commit hash
_restore(commit_hash)

# Restore using commit name
_restore(name)

# View commit log by hash
_log(hash)

# View commit log by name
_log_by_name(name)
```

---

## 🧪 Example Workflow

```bash
# Track current directory
_add(".")

# Make a commit
_commit("initial commit", "v1")

# Modify files...

# Commit again
_commit("updated files", "v2")

# Restore previous version
_restore("v1")
```

---

## 🧩 How It Works (Simplified)

* Files are tracked and stored as **snapshots**
* Each commit represents the state of tracked files at that moment
* Restore operations revert files back to a previous snapshot
* Logs help you navigate through commit history

---

## ⚡ Why This Project?

This project was built to:

* Understand how tools like Git work internally
* Explore concepts like commits, history, and restoration
* Learn by building instead of just using

---

## 🔮 Upcoming Features

* 🧬 Hash-based storage optimization
  (same files → same hash → reduced storage)
* 📉 Diff-based storage instead of full snapshots
* 🌿 Basic branching support (maybe 👀)

---

## 📌 Limitations

* Not distributed like Git
* No advanced merging (yet)
* Stores full snapshots (for now)
* Designed for learning, not production use

---

## 👤 Author

**Nemesis**
📅 Started on: 23/03/2026

---

## 💡 Inspiration

> "You don’t really understand something until you build it yourself."

---

## ⭐ If you like this

Give it a star ⭐ — or better, try building your own version!

---

