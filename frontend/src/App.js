import { useState } from 'react';
import styles from './App.module.css';
import Home from './pages/Home/Home';
import Chat from './pages/Chat/Chat';

function App() {
  const [currentPage, setCurrentPage] = useState('home');

  return (
    <div className={styles.app}>
      <nav className={styles.navbar}>
        <div className={styles.navContent}>
          <div className={styles.logo}>AI Diagnostics</div>
          <ul className={styles.navLinks}>
            <li>
              <button
                className={currentPage === 'home' ? styles.active : ''}
                onClick={() => setCurrentPage('home')}
              >
                Home
              </button>
            </li>
            <li>
              <button
                className={currentPage === 'chat' ? styles.active : ''}
                onClick={() => setCurrentPage('chat')}
              >
                Chat
              </button>
            </li>
          </ul>
        </div>
      </nav>

      <div className={styles.pageContent}>
        {currentPage === 'home' && <Home />}
        {currentPage === 'chat' && <Chat />}
      </div>
    </div>
  );
}

export default App;
