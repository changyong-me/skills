# Writing skills

## Choose how the skill starts

Use explicit invocation when the user decides whether to start the task. Write a short description for someone choosing a skill.

Allow automatic invocation when an agent should recognize the task on its own or another skill needs the guidance. Name each distinct situation in the description once. Use the terms people already use for the task.

## Decide what to split

Keep shared decisions and required steps in the main file. Move details needed by one branch into a linked reference. Give a branch its own skill when it has an independent trigger or several skills need to invoke it.

If agents miss a reference, make its trigger more precise before moving the content inline. If they skip a step, make its completion condition observable. Try the same task with and without a disputed instruction and keep it only if it improves the result.
