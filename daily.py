# Create a new directed graph
dot = 'Daily Routine'

# Define steps in the daily routine
routine = [
    "Start",
    "Wake Up",
    "Brush Teeth",
    "Take Shower",
    "Eat Breakfast",
    "Go to School/Work",
    "Study/Work",
    "Eat Lunch",
    "Take Nap",
    "Exercise",
    "Eat Dinner",
    "Relax",
    "Go to Bed",
    "End"
]

# Add nodes and edges
for i in range(len(routine) - 1):
    dot.node(str(i), routine[i])
    dot.node(str(i+1), routine[i+1])
    dot.edge(str(i), str(i+1))

# Save and render the flowchart as PNG and PDF
dot.render('daily_routine_flowchart', format='png', cleanup=True)
dot.render('daily_routine_flowchart', format='pdf', cleanup=True)

print("Flowchart generated as 'daily_routine_flowchart.png' and 'daily_routine_flowchart.pdf'")
