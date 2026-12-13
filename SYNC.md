# Instructor-only experiment: automatic GitHub commits from Drive

Not part of the workshop or its submission requirements. Do not distribute this setup to learners. Use the regular Colab GitHub save for the class. Use autosync only if you are comfortable maintaining your own credentials and your organization allows Google Apps Script and GitHub token use. This one-way integration reads **one** Drive notebook and updates **one** existing file on **one** workshop branch. It does not watch the whole Drive, publish anything publicly, change workflows, or push to main. Saved code and Markdown are preserved; execution outputs are stripped. It compares content, so unchanged saves do not create commits. This is polling, not a real-time bridge.

## Connect one time

1. Confirm your personal Drive copy saves correctly. Save the current notebook to your GitHub workshop branch and path using the normal Colab command. The two copies must start with matching code and Markdown.
2. In GitHub, create a short-lived **fine-grained token** for only your learner repository, with **Contents: Read and write** and its default Metadata access. Do not enable workflow editing, packages, or access to unrelated repositories.
3. Create a **private personal** Apps Script project. Paste [Code.gs](sync/Code.gs). In **Project Settings → Script properties**, add `DRIVE_FILE_ID` (your copied notebook's Drive file ID), `GITHUB_REPO` (your `owner/repo`), `GITHUB_BRANCH` (your `workshop/<your-id>`), and `GITHUB_TOKEN`. Do not share the script, paste the token into a notebook, or include it in a screenshot. Script editors can read project properties.
4. Run `syncAwlawiya` manually and review Google authorization. The first matching comparison should say **No source or Markdown changes** and record the starting remote hash. Save a harmless Markdown change in Colab. Run the script manually again and verify a commit appears on the workshop branch. If Drive cannot read the file or GitHub cannot write the branch, use the regular Colab save instead.
5. Only after that test, add a **time-driven trigger** for `syncAwlawiya` (for example, every 15 minutes). Trigger execution can drift. For an end-of-day commit, run the function once on demand and verify the commit and Actions result. Saving while offline will not sync until Drive sees the edit.

## Keep only one writer

Do not edit or overwrite the GitHub notebook while autosync is enabled. Disable the trigger once your final notebook commit is verified and before deleting or merging the workshop branch. If the remote notebook changes independently, the script refuses to overwrite it; pause the trigger, reconcile both copies, and only then resume. If you prefer the normal Colab menu again, remove the trigger first. After submitting, remove the trigger and revoke the GitHub token.

[Google installable triggers](https://developers.google.com/apps-script/guides/triggers/installable) · [GitHub Contents API](https://docs.github.com/en/rest/repos/contents#create-or-update-file-contents)
