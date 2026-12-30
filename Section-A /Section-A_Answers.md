Section A — Concept Application

## A1 — Data types and price accuracy

**Question:** Identify the correct Python data type for the order total, delivery distance, payment method, and restaurant availability value. Explain why storing Rs 499.50 as an integer could make a 10% discount calculation inaccurate.

**Answer:** The order total and delivery distance should be stored as `float` values because they can include decimals. The payment method should be a `str`, and whether the restaurant is accepting orders should be a `bool`. If Rs 499.50 is stored as an integer, the value becomes 499 and loses 50 paise. That would make a 10% discount Rs 49.90 instead of Rs 49.95.

## A2 — Dictionary and list of tuples

**Question:** Compare looking up a dish price by name in a list of tuples and in a dictionary. Which gives faster and more readable access, and what is one limitation of the list-of-tuples approach?

**Answer:** A dictionary makes it easy to look up a dish because its name can be used as the key. A list of tuples usually has to be searched item by item, and the code needs to keep track of which position contains the name and which contains the price. That makes a dictionary’s lookup clearer and generally faster.

## A3 — Named function and lambda

**Question:** Explain why a named function defined with `def` suits the multi-condition delivery fee logic. Give one situation in the same app where a lambda would be a better choice.

**Answer:** A named function defined with `def` is a better fit for the delivery fee because the calculation has several conditions. Keeping those rules in a named function makes the code easier to read, test, and update. A lambda could be useful for a short, one-line task such as sorting menu items by price.

## A4 — Saving and loading JSON

**Question:** Describe how to write one order dictionary to a JSON file and read it back. What exception occurs if the file does not exist at read time, and how should the program handle that on its first run?

**Answer:** I would import Python’s `json` module, open the file in write mode using a `with open(...)` block, and use `json.dump` to save the order dictionary. Then I would open the same file in read mode and use `json.load` to read the order back. If the file does not exist during the first run, Python raises `FileNotFoundError`; the program can catch it and start with an empty order list.

## A5 — Rider class and OOP principles

**Question:** Explain why a class is a better design for the rider system than separate variables or a plain dictionary. Identify and explain two OOP principles the class uses.

**Answer:** A `Rider` class suits this system because it keeps each rider’s details together with the actions they can perform, such as assigning and completing a delivery. Encapsulation groups the rider’s data and methods so that updates to the rider’s status happen in one place. Abstraction lets the rest of the program use a method such as `complete_delivery()` without needing to manage every internal change itself.

## A6 — Handling invalid numeric input

**Question:** Explain how to use a `try`–`except` block when the user enters text instead of a number. Name the exception to catch and describe how the program can ask again instead of terminating.

**Answer:** I would put the numeric conversion inside a `try` block and catch `ValueError`, which is raised when text like “two hundred” cannot be converted to a number. The program can display an error message and ask the user to enter the amount again inside a loop. Once the input is valid, it can continue without terminating unexpectedly.
