Git & GitHub Assignment – Flask & MongoDB Projects

This repository documents the complete end-to-end Git and GitHub workflow across Task 1, Task 2, Task 3, and Task 4, covering SSH authentication, cloning, branching, API JSON updates, parallel full-stack development with Flask and MongoDB, sequential commits, git reset --soft, and git rebase.

📋 Task 1: SSH Setup, Branching & Adding Flask Projects


Tasks Completed

1. Created GitHub Repository: Initialized tutedude_Git_and_GitHub on GitHub (@yashuraj7635).
2. Configured SSH Key: Generated an Ed25519 SSH key pair locally and added the public key to GitHub.
3. Cloned via SSH: Cloned the repository locally using its SSH URL and created an initial commit on main.
4. Created Feature Branch (yash_featuers1): Added the Flask projects (project1 and project2) to yash_featuers1 and committed the changes.
5. Merged into main: Merged yash_featuers1 into main and pushed both branches to GitHub.

Commands Executed

powershell
# 1. Generate SSH key & verify connection
ssh-keygen
Get-Content ~/.ssh/id_ed25519.pub | Set-Clipboard
ssh -T git@github.com

# 2. Clone repository via SSH & initialize main branch
git clone git@github.com:yashuraj7635/tutedude_Git_and_GitHub.git
cd tutedude_Git_and_GitHub
echo "# Git & GitHub Assignment" > README.md
git add README.md
git commit -m "Initial commit"

# 3. Create branch, add Flask project files & commit
git checkout -b yash_featuers1
git add .
git commit -m "added flask project from local folder"

# 4. Merge into main & push both branches
git checkout main
git merge yash_featuers1
git push origin main
git push origin yash_featuers1
Use code with caution.

📸 Task 1 Screenshots




📋 Task 2: Updating /api JSON Data in yash_new Branch


Tasks Completed

1. Created _new Branch (yash_new): Created and switched to yash_new from main.
2. Updated JSON Data: Modified project1/data.json (used by the Flask /api route) with updated entries.
3. Committed & Merged: Committed the changes on yash_new, merged into main (resolving any conflicts in favor of yash_new), and pushed updates to GitHub.

Commands Executed

powershell
# 1. Create and switch to yash_new branch
git checkout main
git checkout -b yash_new

# 2. Update project1/data.json and commit
git add project1/data.json
git commit -m "Update data.json in yash_new branch"

# 3. Merge into main & push updates
git checkout main
git merge yash_new
git push origin main
git push origin yash_new
Use code with caution.

📸 Task 2 Screenshot


📋 Task 3: Parallel Feature Development (master_1 & master_2)


Tasks Completed

1. Branch Creation: Created two parallel branches, master_1 and master_2, from main.
2. Frontend Development (master_1): Created project2/templates/todo.html with a To-Do form containing Item Name and Item Description fields.
3. Backend API Development (master_2): Added /todo (GET) and /submit_todo_item (POST) routes in project2/app1.py to store submitted To-Do items in MongoDB (db.todo_items).
4. Merged Both Branches into main: Merged master_1 and master_2 into main and pushed the updates to GitHub.

Commands Executed

powershell
# 1. Create master_1 and master_2 from main
git checkout main
git branch master_1
git branch master_2

# 2. Build & commit To-Do frontend in master_1
git checkout master_1
git add project2/templates/todo.html
git commit -m "Add To-Do frontend form in master_1"
git push -u origin master_1

# 3. Build & commit MongoDB backend route in master_2
git checkout main
git checkout master_2
git add project2/app1.py
git commit -m "Add /submit_todo_item POST route with MongoDB in master_2"
git push -u origin master_2

# 4. Merge both branches into main & push to GitHub
git checkout main
git merge master_1
git merge master_2
git push origin main
Use code with caution.

📸 Task 3 Screenshots




📋 Task 4: Sequential Commits, Soft Reset & Rebase on To-Do Form


Tasks Completed

1. Enhanced To-Do Form in master_1: Added three new input fields (Item ID, Item UUID, and Item Hash) to project2/templates/todo.html.
2. Sequential Commits: Added and committed each field separately in order:
	• Commit 1: item_id is commited (Item ID field)
	• Commit 2: item_uid is commited (Item UUID field)
	• Commit 3: item_hash is commited (Item Hash field)
3. Merged master_1 into main: Integrated the sequential form updates into main.
4. Git Soft Reset on main: Rolled main back to the Item ID commit (8926572) using git reset --soft so subsequent changes remained staged, then re-committed the staged state.
5. Rebased main onto master_1: Executed git rebase main master_1 (resolving merge conflicts without squashing) to preserve all individual commits cleanly on top of main.

Commands Executed

powershell
# 1. Sequential commits in master_1
git checkout master_1

git add project2/templates/todo.html
git commit -m "item_id is commited"

git add project2/templates/todo.html
git commit -m "item_uid is commited"

git add project2/templates/todo.html
git commit -m "item_hash is commited"

# 2. Merge master_1 into main
git checkout main
git merge master_1

# 3. Soft reset to Item ID commit (8926572) & re-commit on main
git log --oneline -n 4
git reset --soft 8926572
git commit -m "Re-commit staged changes after soft reset to item_id"

# 4. Rebase updated main onto master_1 (preserving individual commits)
git rebase main master_1
git add project2/templates/todo.html
git rebase --continue

# 5. Push updated branches to GitHub
git push origin master_1 --force
git checkout main
git push origin main --force
Use code with caution.

📂 Repository Structure

Show Code
Download diagram SVG

▶️ How to Run Locally

1. Install dependencies:powershell
pip install -r project2/requirements.txt
Use code with caution.
2. Run Project 1 (/api route):powershell
python project1/app.py
Use code with caution.
3. Run Project 2 (/todo & /submit_todo_item routes):powershell
python project2/app1.py
Use code with caution.

👤 Author

• GitHub: @yashuraj7635