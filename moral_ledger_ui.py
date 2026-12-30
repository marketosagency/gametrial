"""
Moral Ledger UI System for "Last Light of '44"

Three-axis slider framework:
- Compassion (−5 to +5): Mercy toward prisoners, civilians, enemies
- Pragmatism (−5 to +5): Willingness to make hard choices for mission success
- Honor (−5 to +5): Adherence to military codes and ethical constraints

Connects to resource displays:
- ResourceState: Abundant (+1), Normal (0), Scarcity (−1)
- CasualtiesModifier: Low (−1), Moderate (0), High (+1)

Ending score formula:
Score = (C × 1.0) + (P × 0.5) + (H × 1.0) + (R × 0.5) + (CM × 0.25)
"""

import tkinter as tk
from tkinter import ttk


class MoralAxis:
    """Represents a single moral axis with slider and display."""

    def __init__(self, root, label, from_val=-5, to_val=5, initial=0, x_offset=0):
        self.frame = ttk.LabelFrame(root, text=label, padding=10)
        self.frame.place(relx=0.25 + x_offset, rely=0.5, anchor="center")

        self.variable = tk.IntVar(value=initial)

        # Slider
        self.slider = ttk.Scale(
            self.frame,
            from_=from_val,
            to=to_val,
            variable=self.variable,
            orient="horizontal",
            length=200,
            command=self._on_change
        )
        self.slider.pack(pady=5)

        # Display value
        self.value_label = ttk.Label(self.frame, text=f"{initial:.1f}", font=("Arial", 10))
        self.value_label.pack()

        # Tooltip text
        self.tip_label = ttk.Label(self.frame, text="", foreground="gray", font=("Arial", 8))
        self.tip_label.pack()

        self.from_val = from_val
        self.to_val = to_val
        self._on_change(0)  # Initialize display

    def _on_change(self, value):
        """Update display and trigger any observers."""
        val = self.variable.get()
        self.value_label.config(text=f"{val:.1f}")
        # Could emit event here for other systems to react

    def get_value(self):
        """Return current value as float."""
        return float(self.variable.get())

    def set_value(self, value):
        """Set value, clamped to range."""
        clamped = max(self.from_val, min(self.to_val, value))
        self.variable.set(clamped)
        self._on_change(clamped)


class MoralLedgerUI:
    """Main UI displaying all three moral axes and resource state."""

    def __init__(self, root):
        self.root = root
        self.root.title("Last Light of '44 - Moral Ledger")
        self.root.geometry("600x400")
        self.root.resizable(False, False)

        # Title
        ttk.Label(
            root,
            text="Moral Ledger: Last Light of '44",
            font=("Arial", 16, "bold")
        ).place(relx=0.5, rely=0.1, anchor="center")

        # Subtitle
        ttk.Label(
            root,
            text="Choices shape your campaign's moral trajectory",
            font=("Arial", 10),
            foreground="gray"
        ).place(relx=0.5, rely=0.15, anchor="center")

        # Three moral axes
        self.compassion = MoralAxis(root, "COMPASSION", -5, 5, 0, x_offset=-0.3)
        self.pragmatism = MoralAxis(root, "PRAGMATISM", -5, 5, 0, x_offset=0)
        self.honor = MoralAxis(root, "HONOR", -5, 5, 0, x_offset=0.3)

        # Resource state display
        self.resource_frame = ttk.LabelFrame(root, text="RESOURCE STATE", padding=10)
        self.resource_frame.place(relx=0.5, rely=0.8, anchor="center")

        self.resource_var = tk.StringVar(value="Normal")
        self.resource_label = ttk.Label(
            self.resource_frame,
            textvariable=self.resource_var,
            font=("Arial", 12, "bold")
        )
        self.resource_label.pack()

        # Resource buttons
        btn_frame = ttk.Frame(self.resource_frame)
        btn_frame.pack(pady=5)

        ttk.Button(btn_frame, text="Abundant", width=10,
                  command=lambda: self._set_resource("Abundant")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Normal", width=10,
                  command=lambda: self._set_resource("Normal")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Scarcity", width=10,
                  command=lambda: self._set_resource("Scarcity")).pack(side="left", padx=2)

        # Score display
        self.score_label = ttk.Label(
            root,
            text="Score: —",
            font=("Arial", 14, "bold"),
            foreground="dark green"
        )
        self.score_label.place(relx=0.5, rely=0.9, anchor="center")

        # Ending hint
        self.hint_label = ttk.Label(
            root,
            text="",
            font=("Arial", 9),
            foreground="gray"
        )
        self.hint_label.place(relx=0.5, rely=0.95, anchor="center")

        # Bind slider events to score update
        self.compassion.slider.configure(command=self._update_score)
        self.pragmatism.slider.configure(command=self._update_score)
        self.honor.slider.configure(command=self._update_score)
        self.resource_var.trace_add("write", self._update_score)

        # Casualties modifier (simple buttons for now)
        self.casualties_var = tk.StringVar(value="Moderate")
        ttk.Label(root, text="Casualties:").place(relx=0.1, rely=0.5, anchor="w")
        ttk.Radiobutton(root, text="Low", variable=self.casualties_var,
                       value="Low", command=self._update_score).place(relx=0.15, rely=0.52)
        ttk.Radiobutton(root, text="Moderate", variable=self.casualties_var,
                       value="Moderate", command=self._update_score).place(relx=0.25, rely=0.52)
        ttk.Radiobutton(root, text="High", variable=self.casualties_var,
                       value="High", command=self._update_score).place(relx=0.35, rely=0.52)

    def _set_resource(self, state):
        """Set resource state and update display."""
        self.resource_var.set(state)

    def _update_score(self, *args):
        """Calculate and display current ending eligibility score."""
        c = self.compassion.get_value()
        p = self.pragmatism.get_value()
        h = self.honor.get_value()

        resource_map = {"Abundant": 1.0, "Normal": 0.0, "Scarcity": -1.0}
        r = resource_map.get(self.resource_var.get(), 0.0)

        cm_map = {"Low": -1.0, "Moderate": 0.0, "High": 1.0}
        cm = cm_map.get(self.casualties_var.get(), 0.0)

        # Formula: (C × 1.0) + (P × 0.5) + (H × 1.0) + (R × 0.5) + (CM × 0.25)
        score = (c * 1.0) + (p * 0.5) + (h * 1.0) + (r * 0.5) + (cm * 0.25)

        # Determine ending range
        ending = self._classify_ending(score, c, h)

        self.score_label.config(text=f"Score: {score:.1f}", foreground="dark green")
        self.hint_label.config(text=ending)

    def _classify_ending(self, score, compassion, honor):
        """Map score to ending category with conditions."""
        # Tragedy condition: compassion ≤ −3 OR honor ≤ −3 (overrides score)
        if compassion <= -3 or honor <= -3:
            return "Tragedy — moral collapse, key characters die"

        # Total Victory: score ≥ 8
        if score >= 8:
            return "Total Victory — war ends early, minimal casualties"

        # Hard-Won Victory: 4 ≤ score < 8
        if 4 <= score < 8:
            return "Hard-Won Victory — victory at significant cost"

        # Pyrrhic Victory: −1 ≤ score < 4 (contiguous range, no gap)
        if -1 <= score < 4:
            return "Pyrrhic Victory — win but moral compromise, resources depleted"

        # Negotiated Peace: −3 ≤ score < −1
        if -3 <= score < -1:
            return "Negotiated Peace — ceasefire negotiated, some territory lost"

        # Personal Survival: −5 ≤ score < −3
        if -5 <= score < -3:
            return "Personal Survival — protagonist survives, war continues unresolved"

        # Default/Tragedy catch (score outside all ranges)
        return "Tragedy — moral collapse"


def main():
    root = tk.Tk()
    app = MoralLedgerUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()