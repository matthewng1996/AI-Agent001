# AI-Agent001

An AI agent created from scratch, based on O'Reilly's "An Illustrated Guide to AI Agents".

## Introduction
Hi! Welcome to my repository. I am bad at names, so this AI agent will simply be given the name AI-Agent001. It does not help that the whole repository merely to aid in my understanding of how AI agent works, after which i will expand and use what i have learnt into creating something more practical. 

This agent should be similar to that of an agent harness, and likely future use cases (most likely in other repositories, and hopefully have a more meaningful name), would be close to what i do at work - Cybersecurity.

Some use case I can think of (so far):
- An agent for Penetration Testing
    - Locating vulnerabilities
    - Using pentest tools with guardrails
    - Storage of evidence and logs
    - Reporting
- An agent for Vulnerability Management
    - Trend analysis
    - Reporting
    - Dashboarding
- An agent for Vulnerability Research
    - Creation of POCs
    - Understanding exploits
    - Reporting
- An agent for Security Ops Centres (SOC)
    - Log ingestion and parsing
    - Detection use cases
    - Reporting
    - Reducing log fatigue
- And more....!!!

## Purpose
As a basic agent, this repo would primarily be used to help myself and whoever is reading this, learn the basics of creating an agent, expanding this agent to other cases, or simply just forking this entire repo to set this as your base agent for your own things.

While i am following O'Reilly's book as a guide for this project, I will make modifications from the original book to fit my use case. Changes will be made known in my guide (or future guide if this has not been done at the time of this writing)

## Project Structure (as of latest commit)
```text
AI-Agent001/
├── main.py                # Instantiates the agent
├── agent.py               # The main program that performs tasks, using locally hosted LLM models (Tested for Ollama) 
├── agent_api.py           # Same as the above, but uses LLM models from Gemini (Tested) 
├── llm.py                 # Brain of the agent, but runs on locally hosted models (Tested for Ollama)
├── llm_api.py             # Same as above, but defines the LLM models from Gemini (Tested)
├── utils.py               # Utility/helper functions - currently set to output HTML file for trajectory analysis
├── trajectory.py          # Main trajectory class to track full sequences of reasoning steps, tool calls, observations, and turns an agent takes to finish a given task
└── README.md              # Project overview and setup instructions
```

## Running this project
```
python main.py
```

## Many thanks
Maarten Grootendorst and Jay Alammar for the awesome book!
and anyone who is reading this!

May you find this useful to you, and if you have any feedback/bug/issues, do let me know 😊