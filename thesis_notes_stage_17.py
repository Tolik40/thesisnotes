# === Stage 17: Статусы записей ===
# Project: ThesisNotes
from enum import Enum


class SourceStatus(Enum):
    DRAFT = "черновик"
    COLLECTED = "собран"
    VERIFIED = "проверен"
    ARCHIVED = "архивирован"


SOURCE_STATUS_TRANSITIONS = {
    SourceStatus.DRAFT: {SourceStatus.COLLECTED},
    SourceStatus.COLLECTED: {SourceStatus.VERIFIED},
    SourceStatus.VERIFIED: {SourceStatus.ARCHIVED},
    SourceStatus.ARCHIVED: set(),
}


def can_transition(from_status, to_status):
    return to_status in SOURCE_STATUS_TRANSITIONS.get(from_status, set())


def next_statuses(status):
    return SOURCE_STATUS_TRANSITIONS.get(status, set())


def status_history(status):
    chain = [SourceStatus.DRAFT]
    current = SourceStatus.DRAFT
    while SOURCE_STATUS_TRANSITIONS.get(current):
        for candidate in sorted(SOURCE_STATUS_TRANSITIONS[current], key=lambda s: s.value):
            chain.append(candidate)
            current = candidate
            break
    return chain
