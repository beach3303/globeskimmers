/**
 * pages.config.js - Page routing configuration
 * 
 * This file is AUTO-GENERATED. Do not add imports or modify PAGES manually.
 * Pages are auto-registered when you create files in the ./pages/ folder.
 * (Stale: the Base44 plugin that generated it is gone. New pages are added to
 * PAGES by hand, as Circle, Traveler, Postcards, CityBoard and CityBoards were.)
 * 
 * THE ONLY EDITABLE VALUE: mainPage
 * This controls which page is the landing page (shown when users visit the app).
 * 
 * Example file structure:
 * 
 *   import HomePage from './pages/HomePage';
 *   import Dashboard from './pages/Dashboard';
 *   import Settings from './pages/Settings';
 *   
 *   export const PAGES = {
 *       "HomePage": HomePage,
 *       "Dashboard": Dashboard,
 *       "Settings": Settings,
 *   }
 *   
 *   export const pagesConfig = {
 *       mainPage: "HomePage",
 *       Pages: PAGES,
 *   };
 * 
 * Example with Layout (wraps all pages):
 *
 *   import Home from './pages/Home';
 *   import Settings from './pages/Settings';
 *   import __Layout from './Layout.jsx';
 *
 *   export const PAGES = {
 *       "Home": Home,
 *       "Settings": Settings,
 *   }
 *
 *   export const pagesConfig = {
 *       mainPage: "Passport",   // founder decision 2026-11-20 (1B): the app opens on the Passport, not Nearby
 *       Pages: PAGES,
 *       Layout: __Layout,
 *   };
 *
 * To change the main page from HomePage to Dashboard, use find_replace:
 *   Old: mainPage: "HomePage",
 *   New: mainPage: "Dashboard",
 *
 * The mainPage value must match a key in the PAGES object exactly.
 */
import ATMFinder from './pages/ATMFinder';
import ActivityDetail from './components/attraction/ActivityRedirect';
import AdminAnalytics from './pages/AdminAnalytics';
import Explore from './pages/Explore';
import BasicPhrases from './pages/BasicPhrases';
import Boards from './pages/Boards';
import FriendsNews from './pages/FriendsNews';
import Circle from './pages/Circle';
import CityBoard from './pages/CityBoard';
import CityBoards from './pages/CityBoards';
import CoffeeFinder from './pages/CoffeeFinder';
import ConvenienceStore from './pages/ConvenienceStore';
import CultureInformation from './pages/CultureInformation';
import DemandReport from './pages/DemandReport';
import Home from './pages/Home';
import LocalFavorite from './pages/LocalFavorite';
import Mailbox from './pages/Mailbox';
import MoneyExchange from './pages/MoneyExchange';
import Onboarding from './pages/Onboarding';
import Passport from './pages/Passport';
import Postcards from './pages/Postcards';
import Sent from './pages/Sent';
import Events from './pages/Events';
import Profile from './pages/Profile';
import PerfectDay from './pages/PerfectDay';
import PlacesToEat from './pages/PlacesToEat';
import RestroomFinder from './pages/RestroomFinder';
import SavedLocations from './pages/SavedLocations';
import Settings from './pages/Settings';
import Shopping from './pages/Shopping';
import SuggestPlace from './pages/SuggestPlace';
import Suggestions from './pages/Suggestions';
import ThingsToDo from './pages/ThingsToDo';
import Traveler from './pages/Traveler';
import Weather from './pages/Weather';
import __Layout from './Layout.jsx';


export const PAGES = {
    "ATMFinder": ATMFinder,
    "ActivityDetail": ActivityDetail,
    "AdminAnalytics": AdminAnalytics,
    "Explore": Explore,
    "BasicPhrases": BasicPhrases,
    "Boards": Boards,
    "FriendsNews": FriendsNews,
    "Circle": Circle,
    "CityBoard": CityBoard,
    "CityBoards": CityBoards,
    "CoffeeFinder": CoffeeFinder,
    "ConvenienceStore": ConvenienceStore,
    "CultureInformation": CultureInformation,
    "DemandReport": DemandReport,
    "Home": Home,
    "LocalFavorite": LocalFavorite,
    "Mailbox": Mailbox,
    "MoneyExchange": MoneyExchange,
    "Onboarding": Onboarding,
    "Passport": Passport,
    "Postcards": Postcards,
    "Sent": Sent,
    "Events": Events,
    "Profile": Profile,
    "PerfectDay": PerfectDay,
    "PlacesToEat": PlacesToEat,
    "RestroomFinder": RestroomFinder,
    "SavedLocations": SavedLocations,
    "Settings": Settings,
    "Shopping": Shopping,
    "SuggestPlace": SuggestPlace,
    "Suggestions": Suggestions,
    "ThingsToDo": ThingsToDo,
    "Traveler": Traveler,
    "Weather": Weather,
}

export const pagesConfig = {
    mainPage: "Passport",   // founder decision 2026-11-20 (1B): the app opens on the Passport, not Nearby
    Pages: PAGES,
    Layout: __Layout,
};