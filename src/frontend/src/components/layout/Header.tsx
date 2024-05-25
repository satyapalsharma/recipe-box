import Link from 'next/link';

export function Header() {
  return (
    <header className="bg-white shadow">
      <div className="max-w-7xl mx-auto px-4 py-4 sm:px-6 lg:px-8 flex justify-between items-center">
        <Link href="/" className="text-2xl font-bold text-gray-900">
          Recipe Box
        </Link>
        <nav className="flex gap-4">
          <Link href="/recipes" className="text-gray-600 hover:text-gray-900">
            Recipes
          </Link>
          <Link href="/meal-planner" className="text-gray-600 hover:text-gray-900">
            Meal Planner
          </Link>
          <Link href="/shopping-list" className="text-gray-600 hover:text-gray-900">
            Shopping List
          </Link>
          <Link href="/profile" className="text-gray-600 hover:text-gray-900">
            Profile
          </Link>
        </nav>
      </div>
    </header>
  );
}
