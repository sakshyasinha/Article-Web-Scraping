# Article-Web-Scraping

## About The Project

This Python script is designed to scrape articles from The Guardian's technology section using their API. It fetches article data, extracts the titles and content, and then saves each article's content to separate text files.  The text files are organized in a folder named with the current date and time of the scraping.

## Built With

- Beautiful Soup
- Requests
- Python-dotenv

## Getting Started

This will help you understand how you may give instructions on setting up your project locally.
To get a local copy up and running follow these simple example steps.

## Installation Steps

### Installation from GitHub

Follow these steps to install and set up the project directly from the GitHub repository:

1. **Clone the Repository**
   - Open your terminal or command prompt.
   - Navigate to the directory where you want to install the project.
   - Run the following command to clone the GitHub repository:

     ```
     git clone https://github.com/KalyanMurapaka45/Article-Web-Scraping.git
     ```

2. **Create a Virtual Environment** (Optional but recommended)
   - It's a good practice to create a virtual environment to manage project dependencies.  Run the following command:

     ```
     conda create -p <Environment_Name> python==<python version> -y
     ```

3. **Activate the Virtual Environment** (Optional)
   - Activate the virtual environment based on your operating system:

       ```
       conda activate <Environment_Name>/
       ```

4. **Install Dependencies**
   - Navigate to the project directory:

     ```
     cd Article-Web-Scraping
     ```

   - Run the following command to install project dependencies:

     ```
     pip install -r requirements.txt
     ```

5. **Configure Environment Variables**
   - Create a `.env` file in the project root directory:

     ```
     cp .env.example .env
     ```

   - Open the `.env` file and add your Guardian API key:

     ```
     GUARDIAN_API_KEY=your_actual_api_key_here
     ```

   - See the [Guardian API Key](#guardian-api-key) section below for instructions on obtaining an API key.

6. **Run the Project**
   - Start the project by running the appropriate command:

     ```
     python app.py
     ```

   - Articles will be saved in the `saved_articles` directory with timestamped folders.

7. **Access the Project**
   - Check the `saved_articles` folder for the scraped articles organized by date and time.

## Usage and Configuration

### Guardian API Key

This project requires an API key from The Guardian to fetch article data. If you don't already have one, you can obtain an API key by following these steps:

1. Visit The Guardian Developer Portal:  [The Guardian API Developer Portal](https://open-platform.theguardian.com/access/)

2. Sign up for an account or log in if you already have one.

3. Create a new application and obtain your API key.

### Configuration

Once you have obtained your API key, you need to configure the project to use it:

1. Copy the `.env.example` file to create a new `.env` file:

   ```bash
   cp .env.example . env
   ```

2. Open the `.env` file in a text editor.

3. Replace `your_api_key_here` with your actual Guardian API key:

   ```
   GUARDIAN_API_KEY=your_actual_api_key_here
   ```

4. Save the file.  The `.env` file is already included in `.gitignore` to prevent accidentally committing your API key.

**Important:** Never commit your `.env` file or share your API key publicly.

## Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".
Don't forget to give the project a star! Thanks again!

1. Fork the Project
2. Create your Feature Branch
3. Commit your Changes
4. Push to the Branch
5. Open a Pull Request

## License

Distributed under the GNU General Public License v3.0.  See `LICENSE` for more information.

## Contact

Hema Kalyan Murapaka - [kalyanmurapaka274@gmail.com](mailto:kalyanmurapaka274@gmail. com)

## Acknowledgements

We'd like to extend our gratitude to all individuals and organizations who have played a role in the development and success of this project.  Your support, whether through contributions, inspiration, or encouragement, has been invaluable.  Thank you for being a part of this journey.
