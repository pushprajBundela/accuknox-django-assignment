# AccuKnox Django Assignment
1. post_save is synchronous: Before save, Signal executed, After save. Django waits for signal execution.
2. Same thread: inside and outside both MainThread. Django does not create a new thread by default.
3. Same transaction: inside transaction.atomic(), error rolls back database changes. Output count 0.
4. Rectangle iteration uses __iter__ and yield dictionaries length then width.
