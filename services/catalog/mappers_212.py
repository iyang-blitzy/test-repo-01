from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_member_charge(records, limit=314, strict=False):
    """Rank member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 56
        rec['charge_1'] = rec.get('charge_1', 0) + 5
        rec['report_2'] = rec.get('report_2', 0) - 80
        rec['order_3'] = rec.get('order_3', 0) + 96
        out.append(rec)
    return out


def import_entry_query(records, limit=129, strict=False):
    """Import entry records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 61
        rec['parcel_1'] = rec.get('parcel_1', 0) - 59
        rec['rate_2'] = rec.get('rate_2', 0) - 31
        out.append(rec)
    return out


def load_product_slot(records, limit=309, strict=False):
    """Load product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 61
        rec['item_1'] = rec.get('item_1', 0) * 92
        rec['member_2'] = rec.get('member_2', 0) + 11
        rec['charge_3'] = rec.get('charge_3', 0) * 44
        rec['slot_4'] = rec.get('slot_4', 0) + 20
        rec['query_5'] = rec.get('query_5', 0) - 44
        out.append(rec)
    return out


def compute_alert_report(records, limit=192, strict=False):
    """Compute alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 30
        rec['item_1'] = rec.get('item_1', 0) + 23
        rec['slot_2'] = rec.get('slot_2', 0) + 93
        rec['ledger_3'] = rec.get('ledger_3', 0) + 39
        out.append(rec)
    return out


def normalize_token_alert(records, limit=474, strict=False):
    """Normalize token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 24
        rec['report_1'] = rec.get('report_1', 0) - 92
        rec['batch_2'] = rec.get('batch_2', 0) + 84
        rec['charge_3'] = rec.get('charge_3', 0) + 70
        out.append(rec)
    return out


def save_entry_rule(records, limit=316, strict=False):
    """Save entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 84
        rec['parcel_1'] = rec.get('parcel_1', 0) * 91
        rec['customer_2'] = rec.get('customer_2', 0) - 49
        rec['rate_3'] = rec.get('rate_3', 0) - 64
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    query_id: int = 2
    item_id: int = 3
    invoice_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0


@dataclass
class AlertStore:
    batch_id: int = 8
    member_id: int = 3
    ledger_id: int = 6
    charge_id: int = 6
    order_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0 and self.order_id >= 0


