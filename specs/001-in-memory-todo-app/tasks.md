# Tasks: Phase I – In-Memory Python Console Todo Application

**Input**: Design documents from `specs/001-in-memory-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-contracts.md

## Phase 1: Setup
**Purpose**: Project initialization and basic structure.
- [X] T001 Create project structure in `src/` with `cli`, `app`, `domain`, and `storage` directories.

## Phase 2: Foundational
**Purpose**: Core infrastructure that must be complete before any user story can be implemented.
- [X] T002 [P] Define the `Task` data model in `src/domain/model.py` with `id`, `title`, and `completed` fields.
- [X] T003 Implement the in-memory storage in `src/storage/memory.py` to manage a list of tasks.

## Phase 3: User Story 1 - Add a Task (Priority: P1)
**Goal**: Allow users to add a new task.
**Independent Test**: User can add a task and see it in the list of all tasks.
- [X] T004 [US1] Implement the `add_task` function in `src/app/service.py`.
- [X] T005 [US1] Implement the CLI prompt for adding a task in `src/cli/__main__.py`.

## Phase 4: User Story 2 - View All Tasks (Priority: P1)
**Goal**: Allow users to see all their tasks.
**Independent Test**: User can view a list of all added tasks.
- [X] T006 [US2] Implement the `get_all_tasks` function in `src/app/service.py`.
- [X] T007 [US2] Implement the CLI display for all tasks in `src/cli/__main__.py`.

## Phase 5: User Story 3 - Update a Task (Priority: P2)
**Goal**: Allow users to update an existing task.
**Independent Test**: User can select a task and change its description.
- [X] T008 [US3] Implement the `update_task` function in `src/app/service.py`.
- [X] T009 [US3] Implement the CLI prompt for updating a task in `src/cli/__main__.py`.

## Phase 6: User Story 4 - Mark a Task as Complete (Priority: P2)
**Goal**: Allow users to mark a task as complete.
**Independent Test**: User can select a task and mark it as complete.
- [X] T010 [US4] Implement the `mark_task_as_complete` function in `src/app/service.py`.
- [X] T011 [US4] Implement the CLI prompt for marking a task as complete in `src/cli/__main__.py`.

## Phase 7: User Story 5 - Delete a Task (Priority: P2)
**Goal**: Allow users to delete a task.
**Independent Test**: User can select a task and delete it.
- [X] T012 [US5] Implement the `delete_task` function in `src/app/service.py`.
- [X] T013 [US5] Implement the CLI prompt for deleting a a task in `src/cli/__main__.py`.

## Phase 8: Polish & Cross-Cutting Concerns
**Purpose**: Finalize the application and improve user experience.
- [X] T014 Implement the main application loop in `src/cli/__main__.py` to display the menu and handle user input.
- [X] T015 Add error handling for invalid user input (e.g., non-existent task numbers) in `src/cli/__main__.py`.

## Dependencies & Execution Order
- **Phase 1 (Setup)** must be completed first.
- **Phase 2 (Foundational)** depends on Phase 1.
- **Phases 3-7 (User Stories)** depend on Phase 2. They can be implemented in any order, but the priority from the spec is recommended.
- **Phase 8 (Polish)** depends on all other phases.
