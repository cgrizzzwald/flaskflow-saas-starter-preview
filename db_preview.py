"""
FlaskFlow SaaS Starter - Database Preview
Shows the database schema and approach.
Full implementation available at [Gumroad link]
"""

import os
import psycopg2
from psycopg2.extras import RealDictCursor

DATABASE_URL = os.getenv("DATABASE_URL")

# ============================================================================
# DATABASE SCHEMA
# ============================================================================

SCHEMA_SQL = """
-- Users table
CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  email TEXT NOT NULL UNIQUE,
  tier TEXT NOT NULL DEFAULT 'Basic',
  preferences JSONB DEFAULT '{}',
  marketing_opt_in BOOLEAN NOT NULL DEFAULT FALSE,
  is_admin BOOLEAN NOT NULL DEFAULT FALSE,
  payment_status TEXT NOT NULL DEFAULT 'active',
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Unsubscribe tracking
CREATE TABLE IF NOT EXISTS unsubscribed (
  id SERIAL PRIMARY KEY,
  email TEXT NOT NULL UNIQUE,
  unsubscribed_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- PayPal subscription tracking
CREATE TABLE IF NOT EXISTS paypal_subscriptions (
  id SERIAL PRIMARY KEY,
  subscription_id TEXT NOT NULL UNIQUE,
  email TEXT NOT NULL,
  tier TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active',
  plan_id TEXT,
  last_payment_date TIMESTAMPTZ,
  next_payment_date TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Stripe subscription tracking
CREATE TABLE IF NOT EXISTS stripe_subscriptions (
  id SERIAL PRIMARY KEY,
  subscription_id TEXT NOT NULL UNIQUE,
  customer_id TEXT NOT NULL,
  email TEXT NOT NULL,
  tier TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active',
  price_id TEXT,
  last_payment_date TIMESTAMPTZ,
  next_payment_date TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_tier ON users(tier);
CREATE INDEX IF NOT EXISTS idx_stripe_subscriptions_email ON stripe_subscriptions(email);
CREATE INDEX IF NOT EXISTS idx_paypal_subscriptions_email ON paypal_subscriptions(email);
"""

# ============================================================================
# DATABASE FUNCTIONS (Preview)
# ============================================================================

def get_conn():
    """Get database connection"""
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL not set")
    return psycopg2.connect(DATABASE_URL)


def init_db():
    """
    Initialize database schema
    Full version includes migration handling and error recovery
    """
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(SCHEMA_SQL)
            conn.commit()


def create_user(email, tier='Basic', preferences=None, marketing_opt_in=False):
    """
    Create or update user
    Full implementation includes:
    - Validation
    - Duplicate handling
    - Unsubscribe list management
    - Error handling
    """
    # Full version: Complete implementation
    pass


def get_user_by_email(email):
    """
    Get user by email
    Full implementation returns complete user object with subscription status
    """
    # Full version: Complete query with joins
    pass


def get_user_current_tier(email):
    """
    Get user's effective tier based on active subscriptions
    Priority: Admin > Stripe > PayPal > User.tier
    
    Full implementation includes complex logic to determine active subscriptions
    """
    # Full version: Multi-provider tier resolution
    pass


# ============================================================================
# STRIPE FUNCTIONS (Preview)
# ============================================================================

def create_stripe_subscription(subscription_id, customer_id, email, tier, price_id):
    """
    Create or update Stripe subscription record
    Full implementation includes conflict handling and status updates
    """
    pass


def get_stripe_subscription_by_email(email):
    """Get active Stripe subscription for user"""
    pass


# ============================================================================
# PAYPAL FUNCTIONS (Preview)
# ============================================================================

def create_paypal_subscription(subscription_id, email, tier, plan_id):
    """Create or update PayPal subscription record"""
    pass


def get_paypal_subscription_by_email(email):
    """Get active PayPal subscription for user"""
    pass


# ============================================================================
# NOTES
# ============================================================================

"""
This preview shows the database schema and function signatures.

The full version includes:
- Complete implementations for all functions
- Complex queries for subscription status
- Transaction handling
- Error recovery
- Performance optimizations
- Comprehensive tests

Schema design highlights:
- Separate tables for each payment provider
- JSONB for flexible user preferences
- Unified user management
- Proper indexing for performance

Available on Gumroad: [link]
"""

