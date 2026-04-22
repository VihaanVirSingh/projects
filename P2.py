# Take inputs for x, y, and z
x = int(input("Enter the value for x: "))
y = int(input("Enter the value for y: "))
z = int(input("Enter the value for z: "))

# Create a list of the variables
numbers = [x, y, z]

# Sort the list in ascending order
numbers.sort()

# Assign the sorted values back to x, y, and z
x, y, z = numbers

# Print the updated values
print("The values in ascending order are:")
print("x =", x)
print("y =", y)
print("z =", z)
#done