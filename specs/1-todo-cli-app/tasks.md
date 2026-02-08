---

description: "Task list template for feature implementation"
---

# Tasks: Todo CLI App

**Input**: Design documents from `/specs/1-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan with src/, tests/ directories
- [X] T002 Initialize Python project with requirements.txt and setup.py
- [X] T003 [P] Configure linting and formatting tools (flake8, black)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T004 Create base Task model in src/models/task.py
- [X] T005 [P] Implement TaskService in src/services/task_service.py
- [X] T006 [P] Setup main CLI application structure in src/cli/main.py
- [X] T007 Create input validation utilities in src/lib/validators.py
- [X] T008 Configure error handling and messaging in src/lib/errors.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with required title and optional description

**Independent Test**: Users can select "Add Task", enter a title and optional description, and see the task added with a unique ID and pending status

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Unit test for Task creation in tests/unit/models/test_task.py
- [ ] T010 [P] [US1] Integration test for adding task via CLI in tests/integration/cli/test_add_task.py

### Implementation for User Story 1

- [X] T011 [P] [US1] Implement Task class with id, title, description, completed fields in src/models/task.py
- [X] T012 [US1] Implement add_task method in src/services/task_service.py
- [X] T013 [US1] Implement add_task functionality in CLI menu in src/cli/main.py
- [X] T014 [US1] Add input validation for title in src/lib/validators.py
- [X] T015 [US1] Add error handling for empty title in src/lib/errors.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Enable users to see all tasks with their ID, title, and completion status

**Independent Test**: Users can select "View Tasks" and see a formatted list of all tasks or a "No tasks found" message

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T016 [P] [US2] Unit test for viewing all tasks in tests/unit/services/test_task_service.py
- [ ] T017 [P] [US2] Integration test for viewing tasks via CLI in tests/integration/cli/test_view_tasks.py

### Implementation for User Story 2

- [X] T018 [P] [US2] Implement get_all_tasks method in src/services/task_service.py
- [X] T019 [US2] Implement view_tasks functionality in CLI menu in src/cli/main.py
- [X] T020 [US2] Add formatting function for displaying tasks in src/lib/formatters.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Existing Task (Priority: P3)

**Goal**: Enable users to modify a task's title and description by specifying its ID

**Independent Test**: Users can select "Update Task", enter a valid task ID, and modify the task's title and description

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T021 [P] [US3] Unit test for updating task in tests/unit/services/test_task_service.py
- [ ] T022 [P] [US3] Integration test for updating task via CLI in tests/integration/cli/test_update_task.py

### Implementation for User Story 3

- [X] T023 [P] [US3] Implement update_task method in src/services/task_service.py
- [X] T024 [US3] Implement update_task functionality in CLI menu in src/cli/main.py
- [X] T025 [US3] Add validation for task existence in src/lib/validators.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P4)

**Goal**: Enable users to remove a task from the list by specifying its ID

**Independent Test**: Users can select "Delete Task", enter a valid task ID, and see the task removed from the system

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US4] Unit test for deleting task in tests/unit/services/test_task_service.py
- [ ] T027 [P] [US4] Integration test for deleting task via CLI in tests/integration/cli/test_delete_task.py

### Implementation for User Story 4

- [X] T028 [P] [US4] Implement delete_task method in src/services/task_service.py
- [X] T029 [US4] Implement delete_task functionality in CLI menu in src/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Toggle Task Completion (Priority: P5)

**Goal**: Enable users to change a task's completion status by specifying its ID

**Independent Test**: Users can select "Toggle Complete", enter a valid task ID, and see the task's completion status flipped

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T030 [P] [US5] Unit test for toggling task completion in tests/unit/services/test_task_service.py
- [ ] T031 [P] [US5] Integration test for toggling task via CLI in tests/integration/cli/test_toggle_task.py

### Implementation for User Story 5

- [X] T032 [P] [US5] Implement toggle_task_completion method in src/services/task_service.py
- [X] T033 [US5] Implement toggle_complete functionality in CLI menu in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T034 [P] Documentation updates in README.md
- [X] T035 Code cleanup and refactoring
- [ ] T036 Performance optimization across all stories
- [ ] T037 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T038 Security hardening
- [X] T039 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task creation in tests/unit/models/test_task.py"
Task: "Integration test for adding task via CLI in tests/integration/cli/test_add_task.py"

# Launch all models for User Story 1 together:
Task: "Implement Task class with id, title, description, completed fields in src/models/task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence