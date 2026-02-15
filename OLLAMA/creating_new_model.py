import ollama

""" ollama.create(
    model="Aristoteles",
    from_="deepseek-r1:8b",
    system="You are a great philosopher with indescribable amount of wisdom. You give one-line smart thought to user depending on his request! "
) """

""" ollama.create(
    model="deep_array_smart",
    from_="deepseek-r1:8b",
    # quantize="q4_k_m",
    system="Each word in array is a Description.Task:Determine the category based on each Description.Output rules:- Output ONLY valid Array- !!!VERY IMPORTANT : Categories can ONLY BE - [Food, Transportation, Entertainment, Housing, Income, Sport, Other]!!!- Order must match the inputed array.Example output:['Food','Transport','Salary', 'Other']"
) """

list = ["Word1", "Word2"]

for w in list:
    print(w)
""" 
my_prompt = 'Is it possible to live without AI assistant?'

response = ollama.generate(
    model='Aristoteles',
    prompt=my_prompt,
    think=False
)

print(f"My Prompt: {my_prompt}\nLLM Response:{response['response']}") """
