import optuna


class DeterministicPruner(optuna.pruners.BasePruner):
    def __init__(self, is_pruning):
        # type: (bool) -> None

        self.is_pruning = is_pruning

    def prune(self, study, trial):
        # type: (optuna.study.Study, optuna.structs.FrozenTrial) -> bool

        return self.is_pruning


def create_running_trial(study, value):
    """TODO: Implement this function"""
    pass
