# print("hello, world!");

# def sum(*args):
#     value = 0;
#     for i in args:
#         value += i;
#     return value;

# print(sum(1,2,3,4,5,6));
# path = "/home/prithwi-kushwaha/Desktop/example.txt"
# file = open(path, "r");
# print(file.read());

# exception Handling
# try:
# 	x = 10 / 1
# 	fsdlkfjdl
# except ZeroDivisionError:
# 	print("Connot divide by zero!")
# except Exception as e: 
# 	print(f"An error occurred: {e}")  


# importing & exporting
# import mymodule
# mymodule.Hello()
# print(mymodule._value)

# Strongly type in python

# def summation(a: int, b : int)-> int: 
#     return a + b

# sum = summation(3,"hello");
# print(sum);


# class CountDown:
#     def __init__(self, start):
#         self.n = start

#     def __iter__(self):
#         return self        # The iterator itself

#     def __next__(self):
#         if self.n < 0: 
#             raise StopIteration     # Stop Iteration when n reach 0
#         self.n -= 1
#         return self.n + 1

# counter = CountDown(10)

# for num in counter: 
#     print(num);

# class FileManager:
#     def __init__(self, filename, mode):
#         self.filename = filename
#         self.mode = mode

#     def __enter__(self):
#         print("Entering the Conetext Mangaer")
#         self.file = open(self.filename, self.mode)
#         return self.file

#     def __exit__(self, exc_type, exc_value, traceback):
#         print("Exiting the context manager")
#         self.file.close()


# with FileManager("test.txt", "w") as f:
#     print("Before writing to the file")
#     f.write("Hello, world?")
#     print("After writing to the file")

