# Tasks: GUI Transformation for Math Game

**Feature Branch**: `001-complete-gui-transformation`  
**Input**: Design documents from `/specs/001-complete-gui-transformation/`  
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, quickstart.md ✅

**Tests**: Not requested in specification - manual acceptance testing only

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description with file path`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure for GUI development

- [X] T001 Create gui/ package directory structure (gui/__init__.py, gui/app.py, gui/components.py, gui/styles.py)
- [X] T002 [P] Create game_logic.py at repository root for shared game logic
- [X] T003 [P] Create main_gui.py at repository root as GUI entry point

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core game logic and styling that MUST be complete before ANY user story implementation

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Extract generate_question() function to game_logic.py (returns tuple of question string and answer)
- [X] T005 [P] Extract validate_answer() function to game_logic.py (validates user input, returns status: "correct", "incorrect", or "invalid")
- [X] T006 [P] Define color constants in gui/styles.py (BG_COLOR='#FFFFFF', FG_COLOR='#000000')
- [X] T007 [P] Define font constants in gui/styles.py (QUESTION_FONT, TIMER_FONT, SCORE_FONT, INPUT_FONT, GAMEOVER_FONT)
- [X] T008 [P] Define layout constants in gui/styles.py (MIN_WIDTH=400, MIN_HEIGHT=300, DEFAULT_WIDTH=600, DEFAULT_HEIGHT=400, PADDING=20)
- [X] T009 Create GameState class in gui/app.py with fields: current_question, correct_answer, remaining_time, score, is_game_over, game_over_reason

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Start Game and View Initial Question (Priority: P1) 🎯 MVP

**Goal**: Display initial game interface with question, timer at 5, score at 0, in black and white layout

**Independent Test**: Launch application and verify GUI displays with two-component layout, first question centered, timer in top-left showing "5", score in top-right showing "0", input field at bottom, all in black/white colors

### Implementation for User Story 1

- [X] T010 [US1] Implement setup_window() method in MathGameApp class in gui/app.py (set title, geometry, minsize, background color)
- [X] T011 [US1] Create top_frame and bottom_frame in create_widgets() method in gui/app.py using pack() layout manager
- [X] T012 [P] [US1] Implement create_timer_label() in gui/components.py (returns Label with TIMER_FONT, positioned for top-left)
- [X] T013 [P] [US1] Implement create_score_label() in gui/components.py (returns Label with SCORE_FONT, positioned for top-right)
- [X] T014 [P] [US1] Implement create_question_label() in gui/components.py (returns Label with QUESTION_FONT, positioned for center)
- [X] T015 [P] [US1] Implement create_input_field() in gui/components.py (returns Entry with INPUT_FONT, binds Enter key)
- [X] T016 [US1] Position timer_label in top-left corner using place(relx=0.0, rely=0.0, anchor='nw') in create_widgets() in gui/app.py
- [X] T017 [US1] Position score_label in top-right corner using place(relx=1.0, rely=0.0, anchor='ne') in create_widgets() in gui/app.py
- [X] T018 [US1] Position question_label in center using place(relx=0.5, rely=0.5, anchor='center') in create_widgets() in gui/app.py
- [X] T019 [US1] Add input_entry to bottom_frame using pack() in create_widgets() in gui/app.py
- [X] T020 [US1] Implement start_game() method in gui/app.py (initialize GameState, generate first question, start timer)
- [X] T021 [US1] Implement update_display() method in gui/app.py (refresh all labels with current GameState values)
- [X] T022 [US1] Implement update_timer() method in gui/app.py using after(1000, update_timer) for countdown
- [X] T023 [US1] Wire up MathGameApp initialization in main_gui.py (create Tk root, instantiate MathGameApp, call mainloop)

**Checkpoint**: At this point, launching main_gui.py should display the initial game screen with all elements properly positioned

---

## Phase 4: User Story 2 - Submit Correct Answer and Progress (Priority: P1) 🎯 MVP

**Goal**: Handle correct answer submission, increment score, reset timer, display new question, clear input

**Independent Test**: Enter correct answer and press Enter - verify score increments, timer resets to 5, new question appears, input field clears

### Implementation for User Story 2

- [X] T024 [US2] Implement on_submit_answer(event) method in gui/app.py (gets input value, calls validate_answer)
- [X] T025 [US2] Implement handle_correct_answer() method in gui/app.py (increment score, reset timer to 5, generate new question, clear input, call update_display)
- [X] T026 [US2] Connect Enter key binding in create_input_field() to on_submit_answer callback in gui/app.py
- [X] T027 [US2] Verify timer continues counting down after correct answer in update_timer() method in gui/app.py
- [X] T028 [US2] Implement input field clearing in handle_correct_answer() using input_entry.delete(0, 'end') in gui/app.py

**Checkpoint**: At this point, the core game loop should work - answer questions correctly to continue playing

---

## Phase 5: User Story 3 - Handle Incorrect Answer (Priority: P2)

**Goal**: Display Game Over screen with final score and restart button when incorrect answer submitted

**Independent Test**: Enter wrong numeric answer - verify game ends, shows "Game Over", displays final score, shows restart button, timer stops

### Implementation for User Story 3

- [X] T029 [P] [US3] Implement create_restart_button() in gui/components.py (returns Button with callback)
- [X] T030 [US3] Implement handle_game_over(reason) method in gui/app.py (set is_game_over=True, cancel timer, switch to Game Over display)
- [X] T031 [US3] Add incorrect answer logic in on_submit_answer() - if validate_answer returns "incorrect", call handle_game_over("incorrect") in gui/app.py
- [X] T032 [US3] Create Game Over UI elements in create_widgets(): gameover_label, score_final_label, restart_button in gui/app.py
- [X] T033 [US3] Implement UI switching in handle_game_over() - hide game widgets (question, timer, input), show Game Over widgets in gui/app.py
- [X] T034 [US3] Update game_over_label text to "GAME OVER" using GAMEOVER_FONT in handle_game_over() in gui/app.py
- [X] T035 [US3] Display final score in score_final_label (format: "Your Score: {score}") in handle_game_over() in gui/app.py
- [X] T036 [US3] Implement on_restart() method in gui/app.py (reset GameState, hide Game Over widgets, show game widgets, call start_game)
- [X] T037 [US3] Connect restart_button callback to on_restart() method in gui/app.py
- [X] T038 [US3] Disable input field when is_game_over=True in on_submit_answer() in gui/app.py

**Checkpoint**: At this point, incorrect answers should trigger Game Over with restart capability

---

## Phase 6: User Story 4 - Handle Time Expiration (Priority: P2)

**Goal**: Display Game Over screen when timer reaches 0, with final score and restart button

**Independent Test**: Wait for timer to reach 0 without answering - verify game ends, shows "Game Over", displays final score with restart option

### Implementation for User Story 4

- [X] T039 [US4] Add timeout check in update_timer() - if remaining_time reaches 0, call handle_game_over("timeout") in gui/app.py
- [X] T040 [US4] Cancel timer using after_cancel(timer_id) in handle_game_over() to prevent continued countdown in gui/app.py
- [X] T041 [US4] Handle edge case: if user submits at exactly timer=0, prioritize submission over timeout in on_submit_answer() in gui/app.py
- [X] T042 [US4] Verify Game Over screen displays correctly for timeout reason in handle_game_over() in gui/app.py

**Checkpoint**: At this point, timeout condition should trigger Game Over properly

---

## Phase 7: User Story 5 - Visual Feedback During Gameplay (Priority: P3)

**Goal**: Ensure smooth GUI updates, responsive layout, consistent black/white design

**Independent Test**: Play game and resize window - verify layout adapts, no flickering, colors remain black/white, all text readable

### Implementation for User Story 5

- [X] T043 [P] [US5] Add invalid input handling in on_submit_answer() - if validate_answer returns "invalid", call handle_game_over("invalid") in gui/app.py
- [X] T044 [P] [US5] Verify empty string input triggers Game Over with "invalid" reason in on_submit_answer() in gui/app.py
- [X] T045 [US5] Test and adjust widget positioning to prevent overlap at minimum window size (400x300) in gui/app.py
- [X] T046 [US5] Verify timer updates smoothly every second without flickering using update_display() in gui/app.py
- [X] T047 [US5] Test rapid multiple submissions - ensure only first submission processed in on_submit_answer() in gui/app.py
- [X] T048 [US5] Verify score displays correctly with double/triple digits (10, 100) in update_display() in gui/app.py
- [X] T049 [US5] Test window resize behavior - verify relative positioning (relx/rely) works at various sizes in gui/app.py
- [X] T050 [US5] Verify all widgets use only BG_COLOR and FG_COLOR from styles.py throughout gui/app.py and gui/components.py

**Checkpoint**: All user stories should now be independently functional with polished visuals

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and documentation

- [X] T051 [P] Verify quickstart.md instructions work by following them exactly
- [X] T052 [P] Test all acceptance scenarios from spec.md against implemented application
- [X] T053 [P] Verify all 7 edge cases from spec.md are handled correctly
- [X] T054 Test performance: verify GUI updates occur within 200ms (SC-002) by playing rapid correct answers
- [X] T055 Test performance: verify application launches within 1 second (SC-001)
- [X] T056 Test performance: play 100+ consecutive correct answers to verify no degradation (SC-008)
- [X] T057 Verify minimum window size enforcement (400x300) and usability at that size (SC-004)
- [X] T058 Verify contrast ratio using black #000000 on white #FFFFFF meets 7:1 requirement (SC-005)
- [X] T059 Add docstrings to all functions in game_logic.py, gui/app.py, gui/components.py
- [X] T060 [P] Clean up any console debug prints from development
- [X] T061 Verify original main.py console game still works unchanged

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup (Phase 1) completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational (Phase 2) completion
  - User Story 1 (P1): Can start after Foundational - No dependencies on other stories
  - User Story 2 (P1): Depends on User Story 1 completion (needs game display working)
  - User Story 3 (P2): Depends on User Story 2 completion (needs answer handling)
  - User Story 4 (P2): Can run parallel to User Story 3 (independent timeout logic)
  - User Story 5 (P3): Depends on User Stories 1-4 (polish existing functionality)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

```
Phase 1 (Setup) → Phase 2 (Foundational) → Phase 3 (US1) → Phase 4 (US2) → Phase 5 (US3)
                                                                             ↓
                                                         Phase 6 (US4) ←────┘
                                                              ↓
                                                         Phase 7 (US5)
                                                              ↓
                                                         Phase 8 (Polish)
```

### Within Each User Story

- Components (T012-T015) can run in parallel
- Layout tasks (T016-T019) must follow component creation
- Logic implementation (T020-T023) integrates everything

### Parallel Opportunities

**Phase 1 (Setup)**: All 3 tasks can run in parallel (different files)
```
T001 (gui/ package) || T002 (game_logic.py) || T003 (main_gui.py)
```

**Phase 2 (Foundational)**: Multiple parallel tracks
```
Track 1: T004, T005 (game_logic.py functions)
Track 2: T006, T007, T008 (styles.py constants)
Track 3: T009 (GameState class)
```

**Phase 3 (User Story 1)**: Component creation parallel
```
T012 (timer) || T013 (score) || T014 (question) || T015 (input)
```

**Phase 5 (User Story 3)**: Independent tasks
```
T029 (restart button component) can be created in parallel with T030-T031 planning
```

**Phase 7 (User Story 5)**: Multiple validation tasks
```
T043 (invalid input) || T044 (empty input) || T045 (layout) || T048 (score display)
```

**Phase 8 (Polish)**: Many independent validation tasks
```
T051 (quickstart) || T052 (scenarios) || T053 (edge cases) || T059 (docstrings) || T060 (cleanup)
```

---

## Parallel Example: Foundational Phase

```bash
# Launch all style constants together (Track 2):
Task T006: "Define color constants in gui/styles.py"
Task T007: "Define font constants in gui/styles.py"  
Task T008: "Define layout constants in gui/styles.py"

# While separately:
Task T004: "Extract generate_question() to game_logic.py"
Task T005: "Extract validate_answer() to game_logic.py"
```

---

## Parallel Example: User Story 1 Components

```bash
# Launch all component creation functions together:
Task T012: "Implement create_timer_label() in gui/components.py"
Task T013: "Implement create_score_label() in gui/components.py"
Task T014: "Implement create_question_label() in gui/components.py"
Task T015: "Implement create_input_field() in gui/components.py"
```

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup → File structure ready
2. Complete Phase 2: Foundational → Game logic extracted, styles defined
3. Complete Phase 3: User Story 1 → Display initial game
4. Complete Phase 4: User Story 2 → Core game loop works
5. **STOP and VALIDATE**: Can play game with correct answers only
6. **This is MVP** - functional math game with GUI

### Incremental Delivery

1. **Setup + Foundational** → Can start building UI
2. **+ User Story 1** → Can see game interface (MVP lite)
3. **+ User Story 2** → Can play full game with correct answers (MVP)
4. **+ User Story 3** → Incorrect answers handled
5. **+ User Story 4** → Timeout handled  
6. **+ User Story 5** → Polish and edge cases
7. **+ Polish** → Production ready

### Single Developer Strategy

**Week 1:**
- Day 1: Phases 1-2 (Setup + Foundational)
- Day 2-3: Phase 3 (User Story 1 - Display)
- Day 4: Phase 4 (User Story 2 - Core Loop)
- Day 5: Test MVP, fix issues

**Week 2:**
- Day 1: Phase 5 (User Story 3 - Incorrect)
- Day 2: Phase 6 (User Story 4 - Timeout)
- Day 3: Phase 7 (User Story 5 - Polish)
- Day 4-5: Phase 8 (Final validation)

---

## Task Count Summary

- **Total Tasks**: 61
- **Phase 1 (Setup)**: 3 tasks
- **Phase 2 (Foundational)**: 6 tasks (BLOCKING)
- **Phase 3 (User Story 1)**: 14 tasks - MVP display
- **Phase 4 (User Story 2)**: 5 tasks - MVP core loop
- **Phase 5 (User Story 3)**: 10 tasks - Game Over (incorrect)
- **Phase 6 (User Story 4)**: 4 tasks - Game Over (timeout)
- **Phase 7 (User Story 5)**: 8 tasks - Polish & edge cases
- **Phase 8 (Final Polish)**: 11 tasks - Validation

**Parallelizable Tasks**: 20 tasks marked with [P] (33% can run in parallel with proper planning)

**MVP Scope**: Phases 1-4 (28 tasks) = Functional game with correct answer handling

**Full Feature**: All phases (61 tasks) = Complete GUI with all error handling and polish

---

## Notes

- Tasks use exact file paths per plan.md structure
- [P] marker indicates tasks that can run in parallel (different files)
- [US#] marker maps task to specific user story for traceability
- Each phase has a checkpoint to validate functionality
- Tests are NOT included (not requested in spec)
- Manual acceptance testing will use scenarios from spec.md
- Stop after Phase 4 for MVP demonstration
- All tasks include specific method/function names for clarity
- Game logic extraction (T004, T005) is critical for code reuse
- Tkinter's after() method is used instead of threading for timer
