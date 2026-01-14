# 變更管理文檔模板 (Change Management Document Templates)

## 📋 概述 (Overview)

This directory contains the core document templates required for AISDLC change management processes, supporting complete requirements change lifecycle management.

These templates are designed to work with the [requirements-change-management workflow](../requirements-change-management.md), ensuring traceability and documentation consistency throughout the change process.

## 📁 文檔模板清單 (Template List)

| Template Name | Purpose | When to Use | Responsible Role |
|---------|------|----------|----------|
| [Change_Request_Template.md](./Change_Request_Template.md) | Record detailed information of change requests | When submitting a change request | Requester/SA |
| [Change_Impact_Analysis_Template.md](./Change_Impact_Analysis_Template.md) | Analyze the impact of changes on systems and documents | During impact analysis phase | SA/BA/SD |
| [Change_Approval_Record_Template.md](./Change_Approval_Record_Template.md) | Record 6-stage human-AI collaboration confirmation and approval process | During approval workflow | PM/PO/SA |
| [Change_History_Log_Template.md](./Change_History_Log_Template.md) | Maintain complete change history for the project | Continuous maintenance | SA/PM |

## 🔄 文檔間關聯關係 (Document Relationships)

```mermaid
graph TD
    A[Change Request] --> B[Impact Analysis]
    B --> C[Approval Record]
    C --> D[History Log]
    
    C --> E[Document Updates]
    E --> F[PRD Update]
    E --> G[FRD Update] 
    E --> H[SRD Update]
    E --> I[AT Update]
    
    F --> D
    G --> D
    H --> D
    I --> D
```

## 📝 使用指南 (Usage Guide)

### 1. New Change Request Processing Flow

#### Step 1: Create Change Request Document
```bash
# Copy template and rename
cp Change_Request_Template.md Change_Request_CR-2024-001.md

# Fill in change request details
# Key fields: Change description, current state analysis, impact estimation, timeline requirements
```

#### Step 2: Perform Impact Analysis
```bash
# Copy impact analysis template
cp Change_Impact_Analysis_Template.md Change_Impact_Analysis_CIA-2024-001.md

# Use AI-assisted multi-dimensional impact analysis
# Focus: PRD→FRD→SRD→AT traceability chain completeness analysis
```

#### Step 3: Record Approval Process
```bash
# Copy approval record template
cp Change_Approval_Record_Template.md Change_Approval_Record_CAR-2024-001.md

# Record detailed process for 6 human-AI collaboration checkpoints
# Ensure complete records for each checkpoint
```

#### Step 4: Update Change History
```bash
# Update history log after change completion
# Record the complete lifecycle and results of the change
```

### 2. Document Naming Conventions

#### File Naming Format
- **Change Request**: `Change_Request_CR-YYYY-NNN.md`
- **Impact Analysis**: `Change_Impact_Analysis_CIA-YYYY-NNN.md`
- **Approval Record**: `Change_Approval_Record_CAR-YYYY-NNN.md`
- **History Log**: `Change_History_Log_[ProjectName].md`

#### Numbering Rules
- **CR**: Change Request
- **CIA**: Change Impact Analysis  
- **CAR**: Change Approval Record
- **YYYY**: Year (e.g., 2024)
- **NNN**: Three-digit sequence number (e.g., 001, 002)

### 3. Workflow Integration

#### Workflow Trigger
```markdown
Please execute requirements change management analysis with the following change information:

**Change Type**: [Add feature/Modify feature/Delete feature, etc.]
**Change Description**: [Detailed description of the change]
**Current System Status**: [Describe current status or provide screenshots]

Please use the requirements-change-management workflow for analysis.
```

#### 6 Checkpoint Mapping
1. **Checkpoint 1: Change Understanding** → Fill in Change_Request template
2. **Checkpoint 2: Impact Scope** → Fill in Change_Impact_Analysis template 
3. **Checkpoint 3: Feasibility Confirmation** → Update Change_Impact_Analysis
4. **Checkpoint 4: Update Content Confirmation** → Record in Change_Approval_Record
5. **Checkpoint 5: Consistency Confirmation** → Record in Change_Approval_Record  
6. **Checkpoint 6: Final Approval** → Complete Change_Approval_Record

## 🎯 最佳實踐 (Best Practices)

### 1. Document Completeness
- ✅ Every change must have a complete set of four documents
- ✅ All required fields must be filled; mark uncertain items as "To Be Confirmed"
- ✅ Ensure related screenshots and attachments are accessible

### 2. Traceability Chain Management
- ✅ Strictly analyze impact following PRD → FRD → SRD → AT order
- ✅ Ensure each level of change has corresponding document updates
- ✅ Maintain consistency in numbering systems (US, AC, AT)

### 3. Human-AI Collaboration Records
- ✅ Thoroughly record the interaction process at each checkpoint
- ✅ Retain AI analysis results and human confirmation comments
- ✅ Document decision rationale and considerations

### 4. Version Control
- ✅ Use Git to track all change documents
- ✅ Mark important changes in commit messages
- ✅ Regularly backup important change records

## ⚠️ 注意事項 (Important Notes)

### 🚨 Must Follow
1. **Never skip any checkpoint**: All 6 checkpoints must be fully executed
2. **Keep documents synchronized**: Update related documents immediately after change completion
3. **Traceability chain integrity**: Ensure PRD→FRD→SRD→AT has no breaks
4. **Complete approval process**: Major changes must go through complete approval

### ⚡ Efficiency Improvements
1. **Pre-fill templates**: Frequently used information can be pre-filled in templates
2. **Batch processing**: Related changes can undergo impact analysis together
3. **Tool assistance**: Use collaboration tools to accelerate approval process
4. **Experience reuse**: Reference handling methods from similar historical changes

## 📊 品質檢查清單 (Quality Checklist)

### Change Request Document Check
- [ ] Change description is clear and specific
- [ ] Current state analysis is complete and accurate
- [ ] Impact scope estimation is reasonable
- [ ] Timeline requirements are clear
- [ ] Related attachments are complete

### Impact Analysis Document Check  
- [ ] Traceability chain analysis is complete (PRD→FRD→SRD→AT)
- [ ] Multi-dimensional impact assessment is detailed
- [ ] Risk identification is thorough
- [ ] Feasibility assessment is objective
- [ ] Implementation recommendations are specific

### Approval Record Document Check
- [ ] All 6 checkpoint records are complete
- [ ] Multi-Agent collaboration records are detailed  
- [ ] Decision rationale is clear
- [ ] Implementation arrangements are clear
- [ ] Monitoring plan is complete

### History Log Maintenance Check
- [ ] Change records are updated timely
- [ ] Statistics are accurate
- [ ] Trend analysis is effective
- [ ] Lessons learned are valuable

## 🔗 相關資源 (Related Resources)

### Core Workflow
- [requirements-change-management.md](../requirements-change-management.md) - Core change management workflow

### Trigger Guides
- [Change Management Trigger Guide](../../prompts/workflow-prompts/4-requirements-change/README.md)
- [Trigger Templates](../../prompts/workflow-prompts/4-requirements-change/templates.md)
- [Usage Examples](../../prompts/workflow-prompts/4-requirements-change/examples.md)

### Related Document Templates
- [PRD Templates](../prd/) - Product Requirements Document templates
- [FRD Templates](../frd/) - Functional Requirements Document templates  
- [SRD Templates](../srd/) - System Requirements Document templates
- [AT Templates](../tests/) - Acceptance Test templates

---

**Important Reminder**: Change management is a critical process for ensuring project quality and traceability. Please strictly follow the templates and processes to ensure every change has complete documentation and approval records.