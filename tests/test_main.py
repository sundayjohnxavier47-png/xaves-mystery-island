import unittest

from main import (
    START_ENERGY,
    handle_command,
    move,
    new_state,
    pick_up,
    search_swamp,
    show_inventory,
)


class TestMovement(unittest.TestCase):
    def test_valid_move_costs_one_energy(self):
        state = new_state()
        move(state, "north")
        self.assertEqual(state["location"], "Jungle")
        self.assertEqual(state["energy"], START_ENERGY - 1)

    def test_impossible_direction_costs_nothing(self):
        state = new_state()
        message = move(state, "south")
        self.assertEqual(state["location"], "Beach")
        self.assertEqual(state["energy"], START_ENERGY)
        self.assertEqual(message, "You can't go that way.")

    def test_short_direction_works(self):
        state = new_state()
        move(state, "n")
        self.assertEqual(state["location"], "Jungle")


class TestItemsAndGates(unittest.TestCase):
    def test_pick_up_lantern_is_free(self):
        state = new_state()
        move(state, "north")
        pick_up(state)
        self.assertIn("lantern", state["inventory"])
        self.assertEqual(state["energy"], START_ENERGY - 1)

    def test_cannot_pick_up_twice(self):
        state = new_state()
        move(state, "north")
        pick_up(state)
        self.assertEqual(pick_up(state), "You already have the lantern.")
        self.assertEqual(state["inventory"].count("lantern"), 1)

    def test_nothing_to_pick_up_on_beach(self):
        state = new_state()
        self.assertEqual(pick_up(state), "There is nothing to pick up here.")

    def test_cave_without_lantern_is_lost(self):
        state = new_state()
        move(state, "north")
        move(state, "north")
        self.assertEqual(state["status"], "lost")

    def test_bridge_blocked_without_rope(self):
        state = new_state()
        move(state, "north")
        pick_up(state)
        move(state, "north")
        move(state, "north")
        self.assertEqual(state["location"], "Old Bridge")
        before = state["energy"]
        move(state, "north")
        self.assertEqual(state["location"], "Old Bridge")
        self.assertEqual(state["energy"], before)


class TestWinAndLose(unittest.TestCase):
    def test_winning_path(self):
        state = new_state()
        for step in ["north", "take", "north", "take", "north", "north"]:
            handle_command(state, step)
        self.assertEqual(state["status"], "won")
        self.assertEqual(state["location"], "Lighthouse")

    def test_running_out_of_energy_loses(self):
        state = new_state()
        for _ in range(START_ENERGY):
            move(state, "north")
            move(state, "south")
            if state["status"] != "playing":
                break
        self.assertEqual(state["status"], "lost")


class TestSwamp(unittest.TestCase):
    def test_search_restores_full_energy_once(self):
        state = new_state()
        move(state, "north")
        move(state, "east")
        self.assertEqual(state["location"], "Swamp")
        search_swamp(state)
        self.assertEqual(state["energy"], START_ENERGY)
        state["energy"] = 2
        search_swamp(state)
        self.assertEqual(state["energy"], 2)

    def test_search_elsewhere_does_nothing(self):
        state = new_state()
        self.assertEqual(search_swamp(state), "There is nothing to search here.")


class TestInventory(unittest.TestCase):
    def test_empty_inventory_message(self):
        self.assertEqual(show_inventory(new_state()), "Your inventory is empty.")

    def test_unknown_command(self):
        state = new_state()
        self.assertEqual(handle_command(state, "dance"), "I don't understand that command.")


if __name__ == "__main__":
    unittest.main()