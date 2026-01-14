# AISDLC Framework Integration Guide

## 🚀 Integrating AISDLC into Any Project

### One-Minute Quick Integration

#### 1. Integrate Framework into Project (Recommended: Git Submodule)

**Recommended Method: Use Git Submodule**
```bash
cd your-project/
git submodule add <AISDLC-repo-url> aisdlc
git submodule update --init
```

Project structure after integration:
```
your-project/
├── aisdlc/                   # AISDLC Framework (submodule)
│   ├── agent/               # Agent configuration files
│   ├── workflow/            # Workflow process files
│   ├── prompts/             # Prompt templates
│   ├── docs_template/       # Document templates
│   └── AISDLC_INIT.md      # Initialization configuration
├── src/                     # Your project code
└── ...
```

**Alternative Method: Direct Copy (Suitable for quick testing)**
```bash
# Copy agent/, workflow/, prompts/, docs_template/ to project root directory
```

#### 2. Standard Usage Process (Any LLM Tool)

##### Step 1: Load Initialization Configuration
Regardless of which LLM tool you use (ChatGPT, Claude, Copilot, Gemini, etc.), first enter:

**Using Submodule method:**
```
Please load the aisdlc/AISDLC_INIT.md file to establish on-demand workflow-agent mapping relationships.
```

**Using Copy method:**
```
Please load the AISDLC_INIT.md file to establish on-demand workflow-agent mapping relationships.
```

##### Step 2: Confirm Successful Loading
LLM should respond with something like:
```
✅ AISDLC on-demand loading mechanism enabled!
Mapping table loaded: 7 Workflows → Corresponding Agents
Token-saving design: Initialization only ~200 tokens
Ready to receive workflow commands!
```

##### Step 3: Execute Workflow
```
Execute requirements-extraction workflow to analyze my requirements:
[Paste your screenshots or requirements description]
```

## 🎯 On-Demand Loading Advantages

### Token Consumption Comparison
| Loading Method | Initialization | Single Workflow | Total | Savings Rate |
|----------------|---------------|-----------------|-------|--------------|
| Traditional Full Loading | ~2000 tokens | +300 tokens | ~2300 | - |
| On-Demand Loading | ~200 tokens | +400 tokens | ~600 | **74%** |

### Practical Usage Scenarios
```yaml
Scenario 1 - Using single workflow:
  Traditional method: Load all 7 workflow configurations
  On-demand method: Only load the 1 needed
  Savings: 85% tokens

Scenario 2 - Using multiple workflows:
  Traditional method: Load all at once
  On-demand method: Progressive loading + smart caching
  Savings: 40-60% tokens
```

## 🔧 Integration with Different LLM Tools

### ChatGPT (OpenAI)
```
1. Start new conversation
2. Upload or paste AISDLC_INIT.md content
3. Say: "Load this AISDLC configuration"
4. Start using: "Execute [workflow-name]"
```

### Claude (Anthropic)
```
1. Start new conversation
2. Paste AISDLC_INIT.md content
3. Say: "Please load this AISDLC initialization configuration"
4. Execute: "I want to use [workflow-name] to analyze requirements"
```

### Copilot Chat (Microsoft)
```
1. Open Copilot Chat in project root directory
2. Enter: "@workspace Load AISDLC_INIT.md"
3. After confirming successful loading, use workflow
```

### Other LLM Tools
```
General steps:
1. Ensure LLM can read AISDLC_INIT.md
2. Request loading of that configuration file
3. Wait for confirmation of successful loading
4. Start using workflow
```

## ✅ Verifying Integration Correctness

### Post-Loading Checklist
Use these questions to test if LLM loaded correctly:

#### Basic Mapping Test
```
Q: "Which agents are needed for requirements-extraction workflow?"
Correct answer: sa-analyst (primary) + ba-business-analyst (supporting)
```

#### On-Demand Loading Test
```
Q: "I want to execute api-specification workflow"
Correct response should include:
- 🔄 Loading related configurations...
- ✅ Loaded sd-architect (Marcus)
- ✅ Loaded qa-tester (Quincy)
```

#### Rule Execution Test
```
When executing any workflow, it should:
✅ Have clear confirmation points
✅ Follow "when uncertain, ask" principle
✅ Produce documents that conform to AISDLC format
```

## 🔍 Common Integration Issues

### Issue 1: LLM Not Using On-Demand Loading
**Symptom**: Directly executes workflow without showing loading process
**Solution**:
```
Remind LLM: "Please follow the on-demand loading process in AISDLC_INIT.md,
first load the corresponding agent configuration before executing workflow"
```

### Issue 2: Skipping Confirmation Points
**Symptom**: LLM doesn't pause at points marked with 🔴
**Solution**:
```
Remind: "Please strictly execute all MANDATORY confirmation points,
wait for my confirmation at every 🔴 marker"
```

### Issue 3: Agent File Read Failure
**Symptom**: Shows "Unable to load [agent].yaml"
**Solution**:
1. Confirm framework directory is complete (submodule: `aisdlc/`, copy: root directory)
2. Check if file path is correct (submodule: `aisdlc/agent/`, copy: `agent/`)
3. If using submodule, confirm `git submodule update --init` was executed
4. Ensure LLM has file read permissions

### Issue 4: Agent Rules Not Applied
**Symptom**: Execution style doesn't match Agent personality settings
**Solution**:

**Using Submodule method:**
```
Request LLM to reload: "Please re-read aisdlc/agent/sa-analyst.yaml
and strictly execute according to its core_principles"
```

**Using Copy method:**
```
Request LLM to reload: "Please re-read agent/sa-analyst.yaml
and strictly execute according to its core_principles"
```

## 📊 Integration Effectiveness Verification

### Standards for Successful Integration
- ✅ Can load specified Agent on demand
- ✅ Strictly executes confirmation points
- ✅ Produces documents that conform to templates
- ✅ Follows Agent personality rules

### Performance Indicators
```yaml
Loading Efficiency:
  Traditional method: 2-3 seconds to load all configurations
  On-demand method: 0.5 seconds to load mapping + 1 second to load needed agent

Memory Usage:
  Traditional method: Keep 7 workflows + 6 agents in memory
  On-demand method: Only keep currently used configuration

User Experience:
  Traditional method: Long initial wait time, fast subsequent execution
  On-demand method: Fast initial load, dynamic loading during execution
```

## 🔧 Git Submodule Management (Recommended Method)

### Why Use Git Submodule?

**Advantages:**
- ✅ **Version Control** - Precisely track the framework version being used
- ✅ **Easy Updates** - One command to update to latest version
- ✅ **Maintain Independence** - Framework and project code stay separate
- ✅ **Team Synchronization** - All team members use the same version

### Common Operations

#### Initial Integration
```bash
# Add AISDLC as submodule
git submodule add <AISDLC-repo-url> aisdlc
git commit -m "Add AISDLC framework as submodule"
```

#### Team Member Initialization
```bash
# Initialize submodule after cloning project
git clone <your-project-url>
git submodule update --init --recursive
```

#### Update Framework Version
```bash
# Update to latest version
cd aisdlc
git pull origin master
cd ..
git add aisdlc
git commit -m "Update AISDLC to latest version"
```

#### Switch to Specific Version
```bash
cd aisdlc
git checkout v1.2.0  # Switch to specific tag
cd ..
git add aisdlc
git commit -m "Pin AISDLC to v1.2.0"
```

### Multi-Repository Collaboration (Frontend-Backend Separation)

When projects have multiple development repositories, they can share the same documentation:

```
project-backend/
├── src/                     # Backend code
└── aisdlc/                  # Documentation submodule

project-frontend/
├── src/                     # Frontend code
└── aisdlc/                  # Same submodule
```

**Advantages**:
- All teams share the same PRD/FRD
- Ensures consistent requirements understanding
- Document changes sync automatically

## 🚀 Advanced Integration Techniques

### Technique 1: Preset Workflow Binding
In specific types of projects, you can preset commonly used workflows:
```
# Add to project README
## AISDLC Default Configuration
- Requirements Analysis: requirements-extraction
- System Design: user-story-design
- API Specification: api-specification
```

### Technique 2: Customizing Agent Configuration
After integrating the framework, you can adjust Agent configurations to match team style:

**Using Submodule method (Recommended):**
```bash
# Fork the AISDLC repository, modify in your fork
# Then point the submodule to your fork
git submodule set-url aisdlc <your-fork-url>
git submodule update --remote
```

**Using Copy method:**
```yaml
# Directly modify core_principles in agent/sa-analyst.yaml
core_principles:
  - "Human-Centric Validation"
  - "[Your team-specific principle]"
  - "[Your quality standard]"
```


## 💡 Best Practices

### DO (Recommended Practices)
- ✅ Load AISDLC_INIT.md before each use
- ✅ Let LLM show the loading process to confirm correct configuration
- ✅ Patiently cooperate with all confirmation points
- ✅ Regularly check if produced documents conform to templates

### DON'T (Practices to Avoid)
- ❌ Skip initialization and use workflow directly
- ❌ Rush LLM to skip confirmation points
- ❌ Modify core workflow files
- ❌ Force execution without complete agent configuration

---

## 🔄 Continuous Improvement

The AISDLC framework will continue to evolve, suggestions:
1. Regularly update framework files
2. Adjust Agent configuration based on team needs
3. Share usage experiences and improvement suggestions

**Remember**: The value of AISDLC lies in standardizing and automating the requirements analysis phase of the software development life cycle, allowing teams to focus on creating value rather than repetitive work.