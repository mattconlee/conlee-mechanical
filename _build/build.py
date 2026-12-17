# Generate every page of the Conlee Mechanical concept site.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import home, inner, pages
home.build(); inner.build(); pages.build()
print('built')
