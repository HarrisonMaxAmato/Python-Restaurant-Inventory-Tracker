            Restaurant Inventory Tracker
A class dedicated to organzing and tracking low stock inventory.

Diego requested a way to track what inventory is low on stock to better prepare for the friday dinner rush.

The script passes through the data set authenticating the validity of the data, pointing out any peices of data that stand out as incorrect or flawed. Once it has passed through the data it adds the sum of all of each ingredient (for example if it had add 10 cheese then remove 5 it would display 5 as the end result.) and if the sum is below 15 it displays it as Low Inventory, the number chosen was 15 for what is considered low.


The attributes decided for this where name, category, quantity, these were to track the key points of the data needed for diegos request, name describes what it is, category describes what type of produce it is, and quantity is describing how much of a named produce is being added or removed. My main assumption was that low stock is 15 because the average added quantity was around 10 but since we are preparing for a rush and not just your average day I added a 50% increase to account for the increased need of ingredients.



To run the program run this command from the repository's top-level folder: python3 analysis/inventory.py


-- I gained a better understanding of how to debug and clean out invalid data points.

--A much deeper understanding of classes and atributes.

--Being able to grasp the bigger picture of the code, where before it was like trying to read a paragraph and only understand the individual definitons of each word not the whole gestalt of the code. Now while still flawed I can look at the peices and understand the individual sentences.







Edge case one in line 304 there was an item called "another false item" we need to be able to account for when completely irrelevant data is added and to do this 