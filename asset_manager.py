"""
Asset Manager module for handling system assets.
Manages the creation, storage, and retrieval of assets.
"""

class AssetManager:
    def __init__(self):
        """Initialize the asset manager with an empty assets list."""
        self.assets = []

    def add_asset(self, name, asset_type):
        """
        Add a new asset to the system.
        
        Args:
            name (str): Name of the asset
            asset_type (str): Type of asset (Website, Server, etc.)
        """
        asset = {
            'name': name,
            'type': asset_type,
            'risks': []  # Will be populated later
        }
        self.assets.append(asset)
        return asset

    def get_assets(self):
        """
        Get the list of all assets.
        
        Returns:
            list: List of asset dictionaries
        """
        return self.assets

    def get_asset_by_name(self, name):
        """
        Find an asset by its name.
        
        Args:
            name (str): Name of the asset to find
            
        Returns:
            dict or None: Asset dictionary if found, None otherwise
        """
        for asset in self.assets:
            if asset['name'] == name:
                return asset
        return None

    def get_asset_count(self):
        """
        Get the total number of assets.
        
        Returns:
            int: Number of assets
        """
        return len(self.assets)

    def clear_assets(self):
        """Clear all assets from the system."""
        self.assets = []