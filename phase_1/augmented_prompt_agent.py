# TODO: 1 - Import the AugmentedPromptAgent class
from workflow_agents.base_agents import AugmentedPromptAgent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Retrieve OpenAI API key from environment variables
openai_api_key = os.getenv("OPENAI_API_KEY")

prompt = "What is the capital of France?"
persona = "a college professor, your answer always starts with: Dear students,"

# TODO: 2 - Instantiate an object of AugmentedPromptAgent with the required parameters
augmented_agent = AugmentedPromptAgent(openai_api_key, persona)

# TODO: 3 - Send the 'prompt' to the agent and store the response in a variable named 'augmented_agent_response'
augmented_agent_response = augmented_agent.respond(prompt)

# Print the agent's response
print('Prompt:', prompt)
print('Agent response:', augmented_agent_response)
print('Knowledge source: general model knowledge, no external knowledge was supplied.')
print('Persona impact: the response should reflect the college professor persona and start with Dear students, if followed correctly.')

# TODO: 4 - Add a comment explaining:
# - What knowledge the agent likely used to answer the prompt.
#   The agent relied on the general world knowledge stored inside the gpt-3.5-turbo
#   model (it already "knows" that the capital of France is Paris). No external
#   knowledge was provided to it.
# - How the system prompt specifying the persona affected the agent's response.
#   The system prompt forced the model to adopt the "college professor" persona and,
#   because of the persona instruction, the answer starts with "Dear students,".
#   The persona changes the tone/style and the way the answer is framed, but not the
#   underlying factual content.
