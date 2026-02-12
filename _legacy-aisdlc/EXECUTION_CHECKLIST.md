# AISDLC Execution Checklist

## 🎯 Ensuring Correct Execution of AISDLC Framework

### 📋 Pre-Execution Check (Before Execution)

#### ✅ Initialization Check
- [ ] **Load Configuration File**: Have executed `Load AISDLC_INIT.md`
- [ ] **Confirm Mapping Table**: LLM has responded that workflow-agent mapping relationship is loaded
- [ ] **Select Workflow**: Clear about which workflow to execute
- [ ] **Prepare Materials**: Have prepared input materials (screenshots, documents, requirements descriptions, etc.)

#### ✅ Token Efficiency Check
- [ ] **On-Demand Loading**: LLM should use on-demand loading, not full loading
- [ ] **Lightweight Initialization**: Initialization token consumption < 300
- [ ] **Smart Caching**: Don't reload agents already used in same conversation

### 🔄 In-Progress Check (During Execution)

#### ✅ Agent Loading Verification
- [ ] **Loading Display**: LLM shows "🔄 Loading related configurations..."
- [ ] **Primary Agent**: Correctly loaded the primarily responsible Agent
- [ ] **Supporting Agents**: Loaded all supporting collaborative Agents
- [ ] **Configuration Confirmation**: Shows "✅ Applied all Agent rules"

#### ✅ Rule Execution Check
- [ ] **Agent Personality**: Execution style matches corresponding Agent's personality settings
- [ ] **Core Principles**: Follows Agent's core principles
- [ ] **Collaboration Rules**: Supporting Agents participate in corresponding stages
- [ ] **Quality Standards**: Output meets Agent's quality standards

#### ✅ Human-AI Collaboration Verification
- [ ] **Mandatory Confirmation Points**: Pause at all 🔴 markers waiting for confirmation
- [ ] **When Uncertain, Ask**: Proactively ask user when encountering ambiguous situations
- [ ] **Standard Options**: Provide numbered options for user selection
- [ ] **Impact Analysis**: Explain impact and consequences of each option

#### ✅ Workflow Step Check
- [ ] **Step Order**: Execute in the order defined by workflow
- [ ] **Required Steps**: Don't skip any MANDATORY steps
- [ ] **Input Validation**: Verify each step's input is complete
- [ ] **Output Check**: Each step produces expected output

### 📊 Post-Execution Check (After Execution)

#### ✅ Document Output Verification
- [ ] **Template Conformance**: Output documents conform to AISDLC template format
- [ ] **Content Completeness**: Include all necessary sections and content
- [ ] **Complete Traceability Chain**: Establish complete traceability from requirements to implementation
- [ ] **Format Standardization**: Use standard numbering format (US-XXX, AC-XXX-X, etc.)

#### ✅ Quality Standards Check
- [ ] **Requirements Understanding Accurate**: Correctly understand and map user requirements
- [ ] **Business Logic Reasonable**: Business processes and rules design is reasonable
- [ ] **Technical Feasibility**: Technical solution is feasible and reasonable
- [ ] **Acceptance Criteria Testable**: Acceptance criteria are specific and testable

#### ✅ Collaboration Record Check
- [ ] **Decision Records**: Record all important decision processes
- [ ] **Confirmation Point Records**: Record choices and reasons at each confirmation point
- [ ] **Change Tracking**: If there are changes, record change history
- [ ] **Experience Summary**: Summarize experiences and suggestions from execution process

## 🚨 Common Issue Diagnosis

### Issue Type A: Loading Related Issues

#### A1. LLM Not Using On-Demand Loading
**Symptom**: Directly executes workflow without loading process
**Diagnosis**:
- [ ] Check if AISDLC_INIT.md was loaded
- [ ] Confirm if LLM understands on-demand loading mechanism
**Fix**: Re-remind to load configuration file

#### A2. Agent File Read Failure
**Symptom**: Shows "Unable to load [agent].yaml"
**Diagnosis**:
- [ ] Check if agent/ directory exists
- [ ] Confirm if corresponding agent file is complete
- [ ] Check if file path is correct
**Fix**: Ensure file structure is complete

#### A3. Excessive Token Consumption
**Symptom**: Initialization consumes > 500 tokens
**Diagnosis**:
- [ ] Check if full configuration was accidentally loaded
- [ ] Confirm if same agent was loaded repeatedly
**Fix**: Re-execute on-demand loading

### Issue Type B: Execution Related Issues

#### B1. Skipping Confirmation Points
**Symptom**: LLM doesn't pause at 🔴 markers
**Diagnosis**:
- [ ] Check if Agent rules were loaded correctly
- [ ] Confirm workflow's confirmation point settings
**Fix**: Emphasize must execute all MANDATORY confirmation points

#### B2. Agent Personality Mismatch
**Symptom**: Execution style doesn't match expected Agent characteristics
**Diagnosis**:
- [ ] Check if correct Agent was loaded
- [ ] Confirm if Agent's core_principles were applied
**Fix**: Request to reload Agent configuration

#### B3. Missing Collaborative Agent
**Symptom**: Supporting Agents not participating in corresponding stages
**Diagnosis**:
- [ ] Check Supporting Agents settings in mapping table
- [ ] Confirm if collaboration_rules were executed
**Fix**: Explicitly request to load and execute collaborative Agent

### Issue Type C: Output Related Issues

#### C1. Document Format Non-Conformance
**Symptom**: Output doesn't conform to AISDLC template
**Diagnosis**:
- [ ] Check if correct document template was used
- [ ] Confirm if Agent's quality standards were executed
**Fix**: Request to re-produce according to specified template

#### C2. Incomplete Content
**Symptom**: Missing necessary sections or content
**Diagnosis**:
- [ ] Check if workflow was fully executed
- [ ] Confirm if certain steps were skipped
**Fix**: Supplement missing content and steps

## 🎯 Execution Effectiveness Evaluation

### 📊 Quantitative Metrics

#### Token Efficiency
- **Excellent**: < 600 tokens (savings > 70%)
- **Good**: 600-900 tokens (savings 50-70%)
- **Passing**: 900-1200 tokens (savings 30-50%)
- **Needs Improvement**: > 1200 tokens

#### Execution Time
- **Single Workflow**: < 60 minutes
- **Combined Workflow**: < 120 minutes
- **Complete Process**: < 180 minutes

#### Document Quality
- **Format Correctness Rate**: > 95%
- **Content Completeness Rate**: > 90%
- **Executability**: > 85%

### 📈 Qualitative Evaluation

#### User Experience
- [ ] **Easy to Understand**: User can understand the execution process
- [ ] **Appropriate Interaction**: Reasonable number of confirmation points, not too many or too few
- [ ] **Satisfactory Results**: User is satisfied with final output
- [ ] **Transparent Process**: Decision process is traceable and understandable

#### System Performance
- [ ] **Fast Loading**: On-demand loading responds quickly
- [ ] **Stable Execution**: No errors or exceptions
- [ ] **Rule Compliance**: Strictly executes according to configuration
- [ ] **Consistent Output**: Same input produces consistent output

## 🔄 Continuous Improvement Suggestions

### Actions Based on Check Results

#### If Execution Effectiveness is Excellent
- Record successful cases
- Share best practices
- Consider extending to more scenarios

#### If Execution Effectiveness is Good
- Analyze areas that can be improved
- Adjust Agent configuration or Workflow steps
- Improve confirmation point effectiveness

#### If Execution Effectiveness is Poor
- Check if framework configuration is correct
- Retrain LLM's execution patterns
- Consider simplifying complex processes

### Framework Optimization Directions
1. **Improve Token Efficiency**: Further optimize loading mechanism
2. **Improve User Experience**: Reduce unnecessary confirmation points
3. **Enhance Stability**: Strengthen error handling and recovery mechanisms
4. **Extend Applicability**: Support more scenarios and usage methods

---

**Remember**: This checklist is an important tool to ensure correct execution of the AISDLC framework. Regular use of this checklist can help discover and resolve issues, continuously improving execution effectiveness.