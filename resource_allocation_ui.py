"""
Last Light of '44 - Resource Allocation UI

Connects the moral ledger (3-axis slider framework) to resource displays:
- Supplies (bandages, food, resistance ammunition)
- Fuel (vehicles, generators, extraction)
- Intel (cracked Enigma, resistance informant data)
- Moral Capital (unit morale, relationship points)

Resource state modulated by moral ledger state:
- Abundant/Normal/Scarcity based on Compassion/Pragmatism/Honor
- Dynamic modulation: each moral axis shifts resource economy
"""

import tkinter as tk
from tkinter import ttk


class ResourceAllocationUI:
    """
    Main UI displaying resource economy connected to moral ledger.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Last Light of '44 - Resource Allocation")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        # Title
        ttk.Label(
            root,
            text="Resource Allocation: Last Light of '44",
            font=("Arial", 16, "bold")
        ).place(relx=0.5, rely=0.1, anchor="center")

        # Subtitle
        ttk.Label(
            root,
            text="Moral choices shape resource economy",
            font=("Arial", 10),
            foreground="gray"
        ).place(relx=0.5, rely=0.15, anchor="center")

        # Three moral axes (read-only display, connected to game state)
        # Compassion axis
        self.frame_comp = ttk.LabelFrame(root, text="COMPASSION → MERCY ECONOMY", padding=10)
        self.frame_comp.place(relx=0.1, rely=0.35, anchor="w")

        self.compassion_value = ttk.Label(self.frame_comp, text="—", font=("Arial", 10))
        self.compassion_value.pack()

        self.compassion_tip = ttk.Label(
            self.frame_comp,
            text="Mercy to prisoners/civilians generates +supplies, reduces fuel costs",
            foreground="gray",
            font=("Arial", 8)
        )
        self.compassion_tip.pack(pady=2)

        # Pragmatism axis
        self.frame_prag = ttk.LabelFrame(root, text="PRAGMATISM → EFFICIENCY ECONOMY", padding=10)
        self.frame_prag.place(relx=0.5, rely=0.35, anchor="center")

        self.pragmatism_value = ttk.Label(self.frame_prag, text="—", font=("Arial", 10))
        self.pragmatism_value.pack()

        self.pragmatism_tip = ttk.Label(
            self.frame_prag,
            text="Pragmatic choices optimize resource use, minimize waste, moderate fuel consumption",
            foreground="gray",
            font=("Arial", 8)
        )
        self.pragmatism_tip.pack(pady=2)

        # Honor axis
        self.frame_hon = ttk.LabelFrame(root, text="HONOR → TRUST ECONOMY", padding=10)
        self.frame_hon.place(relx=0.9, rely=0.35, anchor="e")

        self.honor_value = ttk.Label(self.frame_hon, text="—", font=("Arial", 10))
        self.honor_value.pack()

        self.honor_tip = ttk.Label(
            self.frame_hon,
            text="Honorable actions build resistance trust, +intel, reduced desertion risk",
            foreground="gray",
            font=("Arial", 8)
        )
        self.honor_tip.pack(pady=2)

        # Resource display frames
        # Supplies
        self.frame_supplies = ttk.LabelFrame(root, text="SUPPLIES", padding=10)
        self.frame_supplies.place(relx=0.1, rely=0.7, anchor="w")

        self.supplies_label = ttk.Label(
            self.frame_supplies,
            text="Supplies: —",
            font=("Arial", 14, "bold")
        )
        self.supplies_label.pack()

        self.supplies_bar = ttk.Progressbar(
            self.frame_supplies,
            length=200,
            mode='determinate'
        )
        self.supplies_bar.pack(pady=5)

        # Fuel
        self.frame_fuel = ttk.LabelFrame(root, text="FUEL", padding=10)
        self.frame_fuel.place(relx=0.5, rely=0.7, anchor="center")

        self.fuel_label = ttk.Label(
            self.frame_fuel,
            text="Fuel: —",
            font=("Arial", 14, "bold")
        )
        self.fuel_label.pack()

        self.fuel_bar = ttk.Progressbar(
            self.frame_fuel,
            length=200,
            mode='determinate'
        )
        self.fuel_bar.pack(pady=5)

        # Intel
        self.frame_intel = ttk.LabelFrame(root, text="INTEL", padding=10)
        self.frame_intel.place(relx=0.9, rely=0.7, anchor="e")

        self.intel_label = ttk.Label(
            self.frame_intel,
            text="Intel: —",
            font=("Arial", 14, "bold")
        )
        self.intel_label.pack()

        self.intel_bar = ttk.Progressbar(
            self.frame_intel,
            length=200,
            mode='determinate'
        )
        self.intel_bar.pack(pady=5)

        # Moral Capital
        self.frame_moral = ttk.LabelFrame(root, text="MORAL CAPITAL", padding=10)
        self.frame_moral.place(relx=0.5, rely=0.9, anchor="center")

        self.moral_label = ttk.Label(
            self.frame_moral,
            text="Moral Capital: —",
            font=("Arial", 12, "bold")
        )
        self.moral_label.pack()

        # Resource state
        self.resource_state_var = tk.StringVar(value="Normal")
        ttk.Label(root, text="Resource State:").place(relx=0.1, rely=0.95, anchor="w")
        ttk.Radiobutton(root, text="Abundant", variable=self.resource_state_var,
                       value="Abundant", command=self._update_resources).place(relx=0.2, rely=0.95)
        ttk.Radiobutton(root, text="Normal", variable=self.resource_state_var,
                       value="Normal", command=self._update_resources).place(relx=0.3, rely=0.95)
        ttk.Radiobutton(root, text="Scarcity", variable=self.resource_state_var,
                       value="Scarcity", command=self._update_resources).place(relx=0.4, rely=0.95)

    def update_moral_values(self, compassion, pragmatism, honor):
        """Update the moral axis displays from game state."""
        self.compassion_value.config(text=f"{compassion:.1f}")
        self.pragmatism_value.config(text=f"{pragmatism:.1f}")
        self.honor_value.config(text=f"{honor:.1f}")
        self._update_resources()

    def _update_resources(self, *args):
        """Calculate and display resource levels based on moral state + resource state."""
        try:
            c = float(self.compassion_value.cget("text").split()[0] or 0)
            p = float(self.pragmatism_value.cget("text").split()[0] or 0)
            h = float(self.honor_value.cget("text").split()[0] or 0)

            resource_state = self.resource_state_var.get()

            # Calculate resource levels using modulated coefficients
            # Base levels (0-100 scale) modified by moral axes and resource state

            # Supplies: Compassion + Honor base, modified by Pragmatism
            supplies_base = 50.0
            supplies_mod = (c * 0.3) + (h * 0.3) + (p * -0.1)
            if resource_state == "Abundant":
                supplies_mod += 20.0
            elif resource_state == "Scarcity":
                supplies_mod -= 20.0
            self.supplies_value = max(0, min(100, supplies_base + supplies_mod))
            self.supplies_label.config(text=f"Supplies: {self.supplies_value:.0f}")
            self.supplies_bar.configure(value=self.supplies_value)

            # Fuel: Pragmatism base, modified by Compassion and resource state
            fuel_base = 50.0
            fuel_mod = (p * 0.4) + (c * -0.1) + (h * 0.1)
            if resource_state == "Abundant":
                fuel_mod += 25.0
            elif resource_state == "Scarcity":
                fuel_mod -= 25.0
            self.fuel_value = max(0, min(100, fuel_base + fuel_mod))
            self.fuel_label.config(text=f"Fuel: {self.fuel_value:.0f}")
            self.fuel_bar.configure(value=self.fuel_value)

            # Intel: Honor + Compassion base, modified by Pragmatism
            intel_base = 50.0
            intel_mod = (h * 0.3) + (c * 0.3) + (p * -0.2)
            if resource_state == "Abundant":
                intel_mod += 30.0
            elif resource_state == "Scarcity":
                intel_mod -= 30.0
            self.intel_value = max(0, min(100, intel_base + intel_mod))
            self.intel_label.config(text=f"Intel: {self.intel_value:.0f}")
            self.intel_bar.configure(value=self.intel_value)

            # Moral Capital: combination of all three + resource state
            moral_base = 50.0
            moral_mod = (c * 0.25) + (p * 0.1) + (h * 0.35)
            if resource_state == "Abundant":
                moral_mod += 15.0
            elif resource_state == "Scarcity":
                moral_mod -= 15.0
            self.moral_value = max(0, min(100, moral_base + moral_mod))
            self.moral_label.config(text=f"Moral Capital: {self.moral_value:.0f}")

        except (ValueError, TypeError):
            # Fallback if text parsing fails
            self.supplies_label.config(text="Supplies: —")
            self.fuel_label.config(text="Fuel: —")
            self.intel_label.config(text="Intel: —")
            self.moral_label.config(text="Moral Capital: —")


def main():
    root = tk.Tk()
    app = ResourceAllocationUI(root)

    # Example: Update with sample moral ledger values
    app.update_moral_values(compassion=3.0, pragmatism=-1.0, honor=4.0)

    root.mainloop()


if __name__ == "__main__":
    main()