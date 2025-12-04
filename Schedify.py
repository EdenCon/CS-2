# Project Title Schedify

# Project Description

## Schedify is a user-friendly weekly organizer designed to help students plan and manage their schoolworks and activities. It allows users to add tasks, set deadlines, view their schedule, and monitor progress, keeping them organized and on track with both personal and academic goals.

## Features

- Add academic and non-academic tasks with descriptions and deadlines and categories.  
- View all tasks for the week in a clear, organized list.  
- Tasks are automatically saved and loaded (autosave feature).  
- Mark tasks as Done or Pending to track progress.  
- Display a short motivational message whenever a task is marked as Done.  
- Update or delete existing tasks if plans change.  
- See a countdown showing how many days remain until each task’s deadline.  
- Tasks are automatically sorted by deadline to help prioritize urgent tasks.

## How to Run the Program

1. Ensure that you have Python installed.   
2. Download the file `schedify.py`.  
3. Open your terminal or command prompt.  
4. Execute the program by pressing F5 or selecting ‘Run’.  
5. Follow the on-screen instructions to add and manage your tasks.

\#\# Example Output  
Welcome to Schedify\!  
1\. Add Task  
2\. View Tasks  
3\. Mark Task as Done  
4\. Update/Delete Task  
5\. Exit

Enter your choice: 1    
Enter task description: Finish Physics Lab Report    
Enter deadline (MM-DD-YYYY): 08-20-2025    
Category (Academic/Non-Academic): Academic    
Task added successfully\!

Enter your choice: 1    
Enter task description: Robotics Club Meeting    
Enter deadline (MM-DD-YYYY): 08-22-2025    
Category (Academic/Non-Academic): Non-Academic    
Task added successfully\!

Enter your choice: 2    
\--- Weekly Tasks \---    
\[1\] Finish Physics Lab Report \- 08-20-2025 \- Academic \- Pending \- 5 days left    
\[2\] Robotics Club Meeting \- 08-22-2025 \- Non-Academic \- Pending \- 7 days left

Enter your choice: 3  
Enter task number to mark as done: 2  
Nice\! You can do this\! 🎉  
Task marked as done.

Enter your choice: 2    
\--- Weekly Tasks \---    
\[1\] Finish Physics Lab Report \- 08-20-2025 \- Academic \- Pending \- 5 days left    
\[2\] Robotics Club Meeting \- 08-22-2025 \- Non-Academic \- Done \- 7 days left

Enter your choice: 4  
Enter task number to update/delete: 1  
Do you want to update (U) or delete (D)?: D  
Task deleted successfully\!

Enter your choice: 2    
\--- Weekly Tasks \---    
\[1\] Robotics Club Meeting \- 08-22-2025 \- Non-Academic \- Done \- 7 days left

Enter your choice: 5  
Saving your tasks…  
All set\!  
Thank you for using Schedify. Keep chasing those goals, you've got this\! ⭐

## Contributors

- Student 1: Kaira Bibera (input validation, user interface)  
- Student 2: Eden Conales (Features section, main functionality listing)
- Student 3: Erolyn Jomoc: (Concept and project idea creation, autosave functionality)  
