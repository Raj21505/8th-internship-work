Pick image from our desired location 

current_dir = os.path.dirname(__file__)
✅ 1️⃣ What is __file__ ?
    __file__ is a special Python variable.
It stores:
    👉 The full path of the current Python file

Example:
    If your main.py is here:
    C:/Users/Pate/ROYALTECHNOSOFT/Royal-Work/Machine-Learning/Tasks/Task-1_(collage-photo)/main.py
Then:
print(__file__)
Output will be something like:
    C:/Users/Pate/.../Task-1_(collage-photo)/main.py
So:
    ✔ __file__ = Full path of current file
    ✔ It includes file name also (main.py)


✅ 2️⃣ What is os.path.dirname() ?
This function means:
    👉 "Give me only the folder path (remove file name)"
Example:
    import os
    print(os.path.dirname("C:/folder/test/main.py"))
Output:
    C:/folder/test

✅ 3️⃣ Now Combine Both
    current_dir = os.path.dirname(__file__)
Step-by-step:
    __file__ → gives full path of main.py
    os.path.dirname() → removes main.py
So now:
    current_dir
    Contains:
        C:/Users/.../Task-1_(collage-photo)
        NOT main.py
        ONLY the folder.




# current_dir = os.path.dirname(__file__)
# image_path = os.path.join(current_dir, "traffic-2.jpg")    --->    Location par thi image ne find karse

& 

# save_path = os.path.join(current_dir, "car_gray.png")    --->    Location par image ne create karse