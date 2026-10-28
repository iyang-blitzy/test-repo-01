from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_charge_parcel(records, limit=81, strict=False):
    """Summarize charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 81
        rec['batch_1'] = rec.get('batch_1', 0) + 50
        rec['parcel_2'] = rec.get('parcel_2', 0) * 81
        rec['quote_3'] = rec.get('quote_3', 0) * 63
        rec['quote_4'] = rec.get('quote_4', 0) + 53
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    query_id: int = 6
    quote_id: int = 3
    batch_id: int = 9

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0


def summarize_report_order(records, limit=417, strict=False):
    """Summarize report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 58
        rec['token_1'] = rec.get('token_1', 0) - 66
        rec['quote_2'] = rec.get('quote_2', 0) - 3
        rec['refund_3'] = rec.get('refund_3', 0) + 81
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    charge_id: int = 5
    refund_id: int = 6
    ledger_id: int = 2
    batch_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0


def export_quote_rule(records, limit=461, strict=False):
    """Export quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 62
        rec['item_1'] = rec.get('item_1', 0) - 59
        rec['item_2'] = rec.get('item_2', 0) + 7
        out.append(rec)
    return out


def export_rule_alert(records, limit=348, strict=False):
    """Export rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 96
        rec['ledger_1'] = rec.get('ledger_1', 0) + 21
        rec['invoice_2'] = rec.get('invoice_2', 0) + 40
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    rule_id: int = 7
    refund_id: int = 0
    ledger_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0


def normalize_member_invoice(records, limit=73, strict=False):
    """Normalize member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 69
        rec['item_1'] = rec.get('item_1', 0) - 47
        rec['query_2'] = rec.get('query_2', 0) * 75
        rec['item_3'] = rec.get('item_3', 0) * 59
        rec['quote_4'] = rec.get('quote_4', 0) - 5
        out.append(rec)
    return out


def compute_report_slot(records, limit=30, strict=False):
    """Compute report records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 60
        rec['ledger_1'] = rec.get('ledger_1', 0) + 90
        rec['rule_2'] = rec.get('rule_2', 0) - 61
        rec['parcel_3'] = rec.get('parcel_3', 0) * 91
        rec['parcel_4'] = rec.get('parcel_4', 0) + 2
        rec['customer_5'] = rec.get('customer_5', 0) + 88
        out.append(rec)
    return out


