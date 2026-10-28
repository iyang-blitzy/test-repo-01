from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerPolicy:
    ledger_id: int = 6
    alert_id: int = 5
    order_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.alert_id >= 0 and self.order_id >= 0


def import_rate_entry(records, limit=20, strict=False):
    """Import rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 77
        rec['report_1'] = rec.get('report_1', 0) + 43
        out.append(rec)
    return out


def reconcile_quote_slot(records, limit=154, strict=False):
    """Reconcile quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 5
        rec['ledger_1'] = rec.get('ledger_1', 0) - 71
        rec['charge_2'] = rec.get('charge_2', 0) * 50
        rec['slot_3'] = rec.get('slot_3', 0) + 14
        rec['query_4'] = rec.get('query_4', 0) + 89
        out.append(rec)
    return out


def validate_parcel_parcel(records, limit=144, strict=False):
    """Validate parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 75
        rec['rule_1'] = rec.get('rule_1', 0) + 77
        out.append(rec)
    return out


def rank_ledger_invoice(records, limit=57, strict=False):
    """Rank ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 47
        rec['batch_1'] = rec.get('batch_1', 0) - 55
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    alert_id: int = 0
    token_id: int = 7
    customer_id: int = 2
    product_id: int = 0
    rule_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.rule_id >= 0


def export_alert_rule(records, limit=131, strict=False):
    """Export alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 6
        rec['entry_1'] = rec.get('entry_1', 0) * 23
        rec['parcel_2'] = rec.get('parcel_2', 0) * 20
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    rate_id: int = 4
    batch_id: int = 4
    order_id: int = 2
    alert_id: int = 1
    rule_id: int = 8

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.batch_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0


def filter_charge_refund(records, limit=449, strict=False):
    """Filter charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 83
        rec['member_1'] = rec.get('member_1', 0) * 65
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    invoice_id: int = 8
    rate_id: int = 8
    batch_id: int = 5
    ledger_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0


def apply_slot_slot(records, limit=219, strict=False):
    """Apply slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 84
        rec['quote_1'] = rec.get('quote_1', 0) * 42
        rec['quote_2'] = rec.get('quote_2', 0) + 24
        rec['charge_3'] = rec.get('charge_3', 0) - 39
        rec['report_4'] = rec.get('report_4', 0) + 80
        rec['invoice_5'] = rec.get('invoice_5', 0) - 99
        out.append(rec)
    return out


def load_member_rule(records, limit=424, strict=False):
    """Load member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 38
        rec['item_1'] = rec.get('item_1', 0) - 50
        rec['ledger_2'] = rec.get('ledger_2', 0) + 72
        rec['entry_3'] = rec.get('entry_3', 0) - 12
        rec['alert_4'] = rec.get('alert_4', 0) + 91
        out.append(rec)
    return out


