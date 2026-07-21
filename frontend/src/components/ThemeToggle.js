import { Moon, Sun } from 'lucide-react';
import { useTheme } from '@/context/ThemeContext';
import { Button } from '@/components/ui/button';

export const ThemeToggle = () => {
  const { theme, toggleTheme } = useTheme();

  return (
    <Button
      data-testid="theme-toggle-button"
      variant="ghost"
      size="icon"
      onClick={toggleTheme}
      aria-label="Toggle theme"
      className="hover:bg-emerald-800/10 dark:hover:bg-[#D4AF37]/10 rounded-full"
    >
      {theme === 'dark' ? (
        <Sun className="w-5 h-5 text-[#D4AF37]" />
      ) : (
        <Moon className="w-5 h-5 text-emerald-800" />
      )}
    </Button>
  );
};
