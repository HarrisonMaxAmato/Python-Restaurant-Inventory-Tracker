# Written Reflection

> **Instructions (delete before your final push):** this file has six
> required sections. Fill each one in based on what you actually built,
> not a generic textbook answer. Every block like this one, starting with
> **Instructions (delete before your final push)**, is guidance from us.
> **Delete each one, and every `_TODO_`, once you've written your
> answer.** Keep the `##` headings and your own writing.

## Assumptions (Question, Assumption, Risk)

> **Instructions (delete before your final push):** list at least 2
> things your stakeholder didn't say that your code still had to decide,
> such as what counts as "low stock." For each one, fill in:
> **Question:** what wasn't specified?
> When is rush hour, 
 >**Assumption:** what did you
> Decide?
> I Decided 6-7pm
> **Risk:** what goes wrong if the assumption is wrong, and how
> would you check it?
>Thankfully since the data doesnt give us times when ingredients are used, while that would have been useful info we dont need to base our work on that metric rather just show the patterns of which ingredents change in quantity.

1. Assumption 1
   When is rush hour?
   I Decided 6-7pm based on my own experience in the restuarant industry, and based on this New York Post article https://nypost.com/2024/07/01/lifestyle/nyc-restaurants-say-hottest-reservations-at-at-7-p-m/
   Thankfully since the data doesnt give us times when ingredients are used, while that would have been useful info we dont need to base our work on that metric rather just show the patterns of which ingredents change in quantity.
   
2. Assumption 2
   Is the data set in chronological order
   - I assume it is in chronological order over the course of a week because what I believe to be the quantity shows up as much larger early on in the very first few rows, but later as it goes on it is much much smaller quanities with only some things being only half as much as early on.
   - A very risky assumption as it is fundamental to answering Diegos question, If for example the data set was randomly order, and we organized data as if it was chronological it would completely warp the story we are tryna make seen here.

   Assumption 3 
   15 is considered low for the sake of what diego wants.
   - I assume 15 is the ideal generic number for what low is considered, at first 10 was the working idea, but then I thought well if the purpose of this info is for rush then wouldnt we want to consider a greater quantity low to cover the rush better.
   - The two risks in this is assumption is one, generically assigning a number when the different categories of produce require different amounts we can be left with spending way to much of specific ingredients that could go bad. Two 15 instead of 10 is a big jump and off a glance it appears the later orders deal with 1-10 mostly but i figured considering Diego specifies rush it would be best to have a bigger buffer.

## The 3+ edge cases you found and handled

> **Instructions (delete before your final push):** for each one, give
> the exact line from your data file, what was wrong with it, and what
> your code does about it. Say whether it skips the line or fixes it. See
> `data/SOURCE.md` for the full list of edge-case types. You need at
> least 3 different types.

1. Line 304 "Another false item" |  elif command == "REMOVE":
            if item is None:
                print(f"SKIPPED - cannot remove {name}: item not in inventory")
            elif quantity > item.quantity: 
2. line 344 "9999 remove All Purpose Flour" 

3. _TODO_

## Function scope


>A variable created inside a function is local to that function. If every variable were visible everywhere, one function might accidentally change another part of the program’s data, causing unexpected behavior and making bugs harder to find.


## Search complexity: linear scan vs. dict lookup

> **Instructions (delete before your final push):** which data structure
> holds your items (a list, a dict keyed by name, or something else)? How
> does `find_item` look an item up by name? Label your `find_item`'s time
> complexity: O(n) for a linear scan, or O(1) on average for a dict
> lookup. Then explain, using your own code, what happens to
> `find_item`'s runtime if the inventory grows from about 25 items to
> 10,000.

_TODO_

## AI-assisted edge-case discovery

> **Instructions (delete before your final push):** your data file has
> more edge cases than the 3 you need, and real business data has
> problems nobody planted on purpose. In 1-2 sentences each: what prompt
> would you give an AI assistant to help you think of more kinds of bad
> or unexpected input than you found by hand? How would you check its
> suggestions before trusting them? Name a specific check, not "I'd be
> careful."

_TODO_

## One real AI prompt, checked

> **Instructions (delete before your final push):** paste one prompt you
> actually used with an AI during this sprint, word for word, in the box
> below. Then fill in the four lines under it:
>
> - **Technique:** which technique(s) it uses (Task / Context / Evidence /
>   Output, one-shot, XML tags, plan mode, tests and edge cases), and
>   where each one shows up in the prompt.
> - **What came back:** the AI's answer, trimmed but not reworded.
> - **How I checked it:** one concrete check you ran yourself: a case you
>   worked by hand, a test you wrote, or re-running your code on your
>   data file.
> - **What the check showed:** was the answer right, partly right, or
>   wrong? What did you keep, change or throw out?
>
> Didn't use AI? Write the prompt you would have used, label it "not
> sent", and run the same check on your own code instead.

```text
(paste your prompt here)
```

- **Technique:** _TODO_
- **What came back:** _TODO_
- **How I checked it:** _TODO_
- **What the check showed:** _TODO_
