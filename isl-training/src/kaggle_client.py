"""
Kaggle API Client for ISL Model Training

This module provides a client for authenticating with Kaggle API and downloading datasets
directly to Google Colab environment.
"""

import os
import json
from pathlib import Path
from typing import Dict, Optional, Tuple
import subprocess


class KaggleAuthenticationError(Exception):
    """Raised when Kaggle API authentication fails"""
    pass


class KaggleDownloadError(Exception):
    """Raised when dataset download fails"""
    pass


class KaggleClient:
    """
    Client for interacting with Kaggle API.
    
    Handles authentication, dataset downloads, and verification.
    """
    
    def __init__(self):
        """Initialize Kaggle client"""
        self.authenticated = False
        self.credentials_path = Path.home() / '.kaggle' / 'kaggle.json'
        
    def authenticate(self, credentials: Optional[Dict[str, str]] = None) -> bool:
        """
        Authenticate with Kaggle API.
        
        Args:
            credentials: Optional dict with 'username' and 'key'. 
                        If None, tries to load from existing kaggle.json
                        
        Returns:
            bool: True if authentication successful
            
        Raises:
            KaggleAuthenticationError: If authentication fails
        """
        try:
            # If credentials provided, write them to kaggle.json
            if credentials:
                self._write_credentials(credentials)
            
            # Verify credentials file exists
            if not self.credentials_path.exists():
                raise KaggleAuthenticationError(
                    "Kaggle credentials not found. Please provide credentials or "
                    "ensure kaggle.json exists at ~/.kaggle/kaggle.json"
                )
            
            # Verify credentials are valid by testing API
            result = subprocess.run(
                ['kaggle', 'datasets', 'list', '--max-size', '1'],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode != 0:
                error_msg = result.stderr.strip()
                if '401' in error_msg or 'Unauthorized' in error_msg:
                    raise KaggleAuthenticationError(
                        "Invalid Kaggle credentials. Please check your username and API key."
                    )
                elif 'forbidden' in error_msg.lower():
                    raise KaggleAuthenticationError(
                        "Access forbidden. Please verify your Kaggle account is active."
                    )
                else:
                    raise KaggleAuthenticationError(
                        f"Kaggle API authentication failed: {error_msg}"
                    )
            
            self.authenticated = True
            return True
            
        except subprocess.TimeoutExpired:
            raise KaggleAuthenticationError(
                "Kaggle API request timed out. Please check your internet connection."
            )
        except FileNotFoundError:
            raise KaggleAuthenticationError(
                "Kaggle CLI not found. Please install kaggle package: pip install kaggle"
            )
        except Exception as e:
            if isinstance(e, KaggleAuthenticationError):
                raise
            raise KaggleAuthenticationError(f"Authentication error: {str(e)}")
    
    def _write_credentials(self, credentials: Dict[str, str]) -> None:
        """
        Write Kaggle credentials to kaggle.json file.
        
        Args:
            credentials: Dict with 'username' and 'key'
        """
        if 'username' not in credentials or 'key' not in credentials:
            raise ValueError("Credentials must contain 'username' and 'key'")
        
        # Create .kaggle directory if it doesn't exist
        kaggle_dir = self.credentials_path.parent
        kaggle_dir.mkdir(parents=True, exist_ok=True)
        
        # Write credentials
        with open(self.credentials_path, 'w') as f:
            json.dump(credentials, f)
        
        # Set proper permissions (read/write for owner only)
        self.credentials_path.chmod(0o600)
    
    def download_dataset(
        self, 
        dataset_id: str, 
        destination: str = 'data/raw',
        unzip: bool = True
    ) -> str:
        """
        Download a Kaggle dataset.
        
        Args:
            dataset_id: Kaggle dataset identifier (format: username/dataset-name)
            destination: Local directory to download to
            unzip: Whether to unzip downloaded files
            
        Returns:
            str: Path to downloaded dataset
            
        Raises:
            KaggleDownloadError: If download fails
        """
        if not self.authenticated:
            raise KaggleDownloadError(
                "Not authenticated. Call authenticate() first."
            )
        
        # Validate dataset ID format
        if '/' not in dataset_id:
            raise ValueError(
                f"Invalid dataset ID format: '{dataset_id}'. "
                "Expected format: 'username/dataset-name'"
            )
        
        # Create destination directory
        dest_path = Path(destination)
        dest_path.mkdir(parents=True, exist_ok=True)
        
        try:
            print(f"Downloading dataset: {dataset_id}")
            print(f"Destination: {dest_path.absolute()}")
            
            # Build download command
            cmd = [
                'kaggle', 'datasets', 'download',
                '-d', dataset_id,
                '-p', str(dest_path)
            ]
            
            if unzip:
                cmd.append('--unzip')
            
            # Execute download
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=3600  # 1 hour timeout for large datasets
            )
            
            if result.returncode != 0:
                error_msg = result.stderr.strip()
                
                if '404' in error_msg or 'not found' in error_msg.lower():
                    raise KaggleDownloadError(
                        f"Dataset not found: {dataset_id}. "
                        "Please verify the dataset ID and ensure you have access."
                    )
                elif 'forbidden' in error_msg.lower():
                    raise KaggleDownloadError(
                        f"Access forbidden to dataset: {dataset_id}. "
                        "Please ensure the dataset is public or you have been granted access."
                    )
                elif 'storage' in error_msg.lower() or 'space' in error_msg.lower():
                    raise KaggleDownloadError(
                        "Insufficient storage space. Please free up space and try again."
                    )
                else:
                    raise KaggleDownloadError(
                        f"Dataset download failed: {error_msg}"
                    )
            
            # Print success message from stdout
            if result.stdout:
                print(result.stdout)
            
            print(f"✓ Dataset downloaded successfully to {dest_path.absolute()}")
            return str(dest_path.absolute())
            
        except subprocess.TimeoutExpired:
            raise KaggleDownloadError(
                "Dataset download timed out. The dataset may be too large or "
                "network connection is slow. Try again or download manually."
            )
        except Exception as e:
            if isinstance(e, KaggleDownloadError):
                raise
            raise KaggleDownloadError(f"Download error: {str(e)}")
    
    def verify_dataset(
        self, 
        dataset_path: str, 
        expected_structure: Optional[Dict] = None
    ) -> Tuple[bool, str]:
        """
        Verify that a downloaded dataset has the expected structure.
        
        Args:
            dataset_path: Path to dataset directory
            expected_structure: Optional dict describing expected files/folders
            
        Returns:
            Tuple[bool, str]: (is_valid, message)
        """
        path = Path(dataset_path)
        
        if not path.exists():
            return False, f"Dataset path does not exist: {dataset_path}"
        
        if not path.is_dir():
            return False, f"Dataset path is not a directory: {dataset_path}"
        
        # Check if directory is empty
        contents = list(path.iterdir())
        if not contents:
            return False, f"Dataset directory is empty: {dataset_path}"
        
        # If expected structure provided, validate it
        if expected_structure:
            for item_name, item_type in expected_structure.items():
                item_path = path / item_name
                
                if not item_path.exists():
                    return False, f"Expected {item_type} not found: {item_name}"
                
                if item_type == 'directory' and not item_path.is_dir():
                    return False, f"Expected directory but found file: {item_name}"
                
                if item_type == 'file' and not item_path.is_file():
                    return False, f"Expected file but found directory: {item_name}"
        
        # Count files
        file_count = sum(1 for _ in path.rglob('*') if _.is_file())
        
        return True, f"Dataset verified: {file_count} files found in {dataset_path}"
    
    def get_dataset_info(self, dataset_id: str) -> Dict:
        """
        Get information about a Kaggle dataset without downloading it.
        
        Args:
            dataset_id: Kaggle dataset identifier
            
        Returns:
            Dict with dataset information
        """
        if not self.authenticated:
            raise KaggleDownloadError(
                "Not authenticated. Call authenticate() first."
            )
        
        try:
            result = subprocess.run(
                ['kaggle', 'datasets', 'list', '-s', dataset_id],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                # Parse output (basic implementation)
                return {
                    'dataset_id': dataset_id,
                    'info': result.stdout.strip()
                }
            else:
                return {
                    'dataset_id': dataset_id,
                    'error': result.stderr.strip()
                }
                
        except Exception as e:
            return {
                'dataset_id': dataset_id,
                'error': str(e)
            }


def load_credentials_from_colab_secrets() -> Optional[Dict[str, str]]:
    """
    Load Kaggle credentials from Google Colab secrets.
    
    Returns:
        Dict with 'username' and 'key', or None if not in Colab or secrets not found
    """
    try:
        from google.colab import userdata
        
        username = userdata.get('KAGGLE_USERNAME')
        key = userdata.get('KAGGLE_KEY')
        
        if username and key:
            return {
                'username': username,
                'key': key
            }
        return None
        
    except ImportError:
        # Not in Colab environment
        return None
    except Exception:
        # Secrets not configured
        return None
